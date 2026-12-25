# `wasm32-wasip1`: building and testing

## Building the target in rustc

To build this target first acquire a copy of [`wasi-sdk`](https://github.com/WebAssembly/wasi-sdk). At this time version
34 is the minimum needed.

Next configure the `WASI_SDK_PATH` environment variable to point to where this
is installed. For example:

```text
export WASI_SDK_PATH=/path/to/wasi-sdk-34.0
```

Next be sure to enable LLD when building Rust from source as LLVM's `wasm-ld`
driver for LLD is required when linking WebAssembly code together. Rust's build
system will automatically pick up any necessary binaries and programs from
`WASI_SDK_PATH`.

## Building Rust programs

The `wasm32-wasip1` target is shipped with rustup so users can install
the target with:

```text
rustup target add wasm32-wasip1
```

Rust programs can be built for that target:

```text
rustc --target wasm32-wasip1 your-code.rs
```

The `wasm32-wasip1` toolchain comes with a self-contained sysroot meaning that
no external compiler is required when building for this target. Users which
build a `staticlib`, however, or use an external `-Clinker`, are recommended to
use [`wasi-sdk`](https://github.com/WebAssembly/wasi-sdk). The minimum version required of [`wasi-sdk`](https://github.com/WebAssembly/wasi-sdk) will change over
time as it's updated in Rust and Rust relies on newer features that [`wasi-sdk`](https://github.com/WebAssembly/wasi-sdk)
has. See the documentation above about building the target in rustc for the
minimum known working version.

## Cross-compilation

This target can be cross-compiled from any hosts.

## Testing

This target is tested in rust-lang/rust CI on all merges. A subset of tests are
run in the `test-various` builder such as the UI tests and libcore tests. This
can be tested locally, for example, with:

```text
./x.py test --target wasm32-wasip1 tests/ui
```

Source: [`wasm32-wasip1`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/wasm32-wasip1.html#building-the-target-in-rustc).
