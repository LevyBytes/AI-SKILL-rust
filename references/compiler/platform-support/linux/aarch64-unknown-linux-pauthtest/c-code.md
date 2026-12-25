# `aarch64-unknown-linux-pauthtest`: C side of the example, running it, and cross-compilation toolchains

## Minimal standalone Rust and C interoperability example

* `c_src/plugin.c`

```c
int add(int a, int b) { return a + b; }
```

* compile: `cargo build --target aarch64-unknown-linux-pauthtest --release`
* run: `./target/aarch64-unknown-linux-pauthtest/release/rust_c_indirect`

Please make sure that `LD_LIBRARY_PATH` points to the directory containing
`libplugin.so`. For example:
`LD_LIBRARY_PATH=./target/aarch64-unknown-linux-pauthtest/release/build/rust_c_indirect-<hash>/out/`.

To inspect pointer authentication behavior in IR, build with:
`RUSTFLAGS="--emit=llvm-ir"`. This generates an LLVM IR file, e.g.:
`target/aarch64-unknown-linux-pauthtest/release/deps/rust_c_indirect-*.ll`.
Relevant excerpt:

```llvm
@_RNvCscVIHJvJIt8C_15rust_c_indirect2OP = internal constant ptr ptrauth (ptr @add, i32 0), align 8

%0 = load volatile ptr, ptr @_RNvCscVIHJvJIt8C_15rust_c_indirect2OP, align 8, !nonnull !5, !noundef !5
%1 = tail call noundef i32 %0(i32 noundef 10, i32 noundef 32) #6 [ "ptrauth"(i32 0, i64 0) ]
```

Which shows that:

* function pointer (`@add`) is signed using `ptrauth`, when global variable is
  initialized,
* the call is performed indirectly via a signed pointer,
* the `ptrauth` operand bundle enforces authentication at call time.

Note, when building crates it is necessary to explicitly point Cargo to the
linker it has to use. This can be achieved by using a `config.toml` file (either
local to the project, or global), or by setting a
`CARGO_TARGET_AARCH64_UNKNOWN_LINUX_PAUTHTEST_LINKER` variable. For example:

* `.cargo/config.toml`

```toml
[target.aarch64-unknown-linux-pauthtest]
linker = "<path_to>/aarch64-unknown-linux-pauthtest-clang"
```

* `export CARGO_TARGET_AARCH64_UNKNOWN_LINUX_PAUTHTEST_LINKER=<path_to>/aarch64-unknown-linux-pauthtest-clang`

Without it Cargo falls back to the system C toolchain (cc) and the compilation
fails.

## Cross-compilation toolchains and C code

This target supports interoperability with C code. A
pointer-authentication-enabled sysroot, built as described in the toolchain
build section of this document, is required. C code must be compiled with a
compiler configuration that supports pointer authentication. Mixed Rust/C
programs are supported and tested (e.g. quicksort examples). Pointer
authentication semantics must be consistent across Rust and C components. Only
dynamic linking is supported.

The target can be cross-compiled from any Linux-based host, but execution
requires an AArch64 system that implements Pointer Authentication (PAC). In
practice, this means a CPU conforming to at least the Armv8.3-A architecture,
where the
[FEAT_PAuth](https://developer.arm.com/documentation/109697/2025_06/Feature-descriptions/The-Armv8-3-architecture-extension?lang=en#md448-the-armv83-architecture-extension__feat_FEAT_PAuth)
extension is defined.

Cross-compilation has been successfully performed on both
`aarch64-unknown-linux-gnu` and `x86_64-unknown-linux-gnu` hosts.

Source: [`aarch64-unknown-linux-pauthtest`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/aarch64-unknown-linux-pauthtest.html#cross-compilation-toolchains-and-c-code).
