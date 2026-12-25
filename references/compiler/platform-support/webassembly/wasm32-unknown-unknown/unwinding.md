# `wasm32-unknown-unknown`: Unwinding

By default the `wasm32-unknown-unknown` target is compiled with `-Cpanic=abort`.
Historically this was due to the fact that there was no way to catch panics in
wasm, but since mid-2025 the WebAssembly [`exception-handling`
proposal](https://github.com/WebAssembly/exception-handling) reached
stabilization. LLVM has support for this proposal as well and when this is all
combined together it's possible to enable `-Cpanic=unwind` on wasm targets.

Compiling wasm targets with `-Cpanic=unwind` is not as easy as just passing
`-Cpanic=unwind`, however:

```sh
$ rustc foo.rs -Cpanic=unwind --target wasm32-unknown-unknown
error: the crate `panic_unwind` does not have the panic strategy `unwind`
```

Notably the precompiled standard library that is shipped through Rustup is
compiled with `-Cpanic=abort`, not `-Cpanic=unwind`. While this is the case
you're going to be required to use Cargo's [`-Zbuild-std`](../../../../cargo/cargo-reference/unstable-features/compiler-and-profile-settings/build-std.md#build-std) feature to build with
unwinding support:

```sh
$ RUSTFLAGS='-Cpanic=unwind' cargo +nightly build --target wasm32-unknown-unknown -Zbuild-std
```

Note, however, that as of 2025-10-03 LLVM is still using the "legacy exception
instructions" by default, not the officially standard version of the
exception-handling proposal:

```sh
$ wasm-tools validate target/wasm32-unknown-unknown/debug/foo.wasm
error: <sysroot>/library/std/src/sys/backtrace.rs:161:5
function `std::sys::backtrace::__rust_begin_short_backtrace` failed to validate

Caused by:
    0: func 2 failed to validate
    1: legacy_exceptions feature required for try instruction (at offset 0x880)
```

Fixing this requires passing `-Cllvm-args=-wasm-use-legacy-eh=false` to the Rust
compiler as well:

```sh
$ RUSTFLAGS='-Cpanic=unwind -Cllvm-args=-wasm-use-legacy-eh=false' cargo +nightly build --target wasm32-unknown-unknown -Zbuild-std
$ wasm-tools validate target/wasm32-unknown-unknown/debug/foo.wasm
```

At this time there are no concrete plans for adding new targets to the Rust
compiler which have `-Cpanic=unwind` enabled-by-default. The most likely route
to having this enabled is that in a few years when the `exception-handling`
target feature is enabled by default in LLVM (due to browsers/runtime support
propagating widely enough) the targets will switch to using `-Cpanic=unwind` by
default. This is not for certain, however, and will likely be accompanied with
either an MCP or an RFC about changing all wasm targets in the same manner. In
the meantime using `-Cpanic=unwind` will require using [`-Zbuild-std`](../../../../cargo/cargo-reference/unstable-features/compiler-and-profile-settings/build-std.md#build-std) and
passing the appropriate flags to rustc.

## The exception tag for panics

Rust panics are currently implemented as a specific class of C++ exceptions.
This is because llvm only supports throwing and catching the C++ exception tag
from `wasm_throw` intrinsic and the lowering for the catchpads emitted by the
Rust try intrinsic.

In particular, llvm throw and catch blocks expect a `WebAssembly.Tag` symbol
called `__cpp_exception`. If it is not defined somewhere, llvm will generate an
Emscripten style import from `env.__cpp_exception`. We don't want this, so we
define the symbol in `libunwind` but only for wasm32-unknown-unknown. WASI
doesn't currently support unwinding at all, and the Emscripten linker provides
the tag in an appropriate manner depending on what sort of binary is being
linked.

Source: [`wasm32-unknown-unknown`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/wasm32-unknown-unknown.html#unwinding).
