# `wasm32-unknown-emscripten`: maintainers and requirements

## `wasm32-unknown-emscripten`

**Tier: 2**

The `wasm32-unknown-emscripten` target is a WebAssembly compilation target which
uses the [Emscripten](https://emscripten.org/) compiler toolchain. Emscripten is
a C/C++ toolchain designed to make it as easy as possible to port C/C++ code
written for Linux to run on the web or in other JavaScript runtimes such as Node.
It thus provides POSIX-compatible (musl) `libc` and `libstd` implementations and
many Linux APIs, access to the OpenGL and SDL APIs, and the ability to run arbitrary
JavaScript code, all based on web APIs using JS glue code. With the
`wasm32-unknown-emscripten` target, Rust code can interoperate with Emscripten's
ecosystem, C/C++ and JS code, and web APIs.

One existing user of this target is the
[`pyodide` project](https://pyodide.org/) which provides a Python runtime in
WebAssembly using Emscripten and compiles Python extension modules written in Rust
to the `wasm32-unknown-emscripten` target.

If you want to generate a standalone WebAssembly binary that does not require
access to the web APIs or the Rust standard library, the
[`wasm32-unknown-unknown`](../wasm32-unknown-unknown/maintainers-and-requirements.md) target may be better
suited for you. However, [`wasm32-unknown-unknown`](../wasm32-unknown-unknown/maintainers-and-requirements.md)
does not (easily) support interop with C/C++ code. Please refer to the
[wasm-bindgen](https://crates.io/crates/wasm-bindgen) crate in case you want to
interoperate with JavaScript with this target.

Like Emscripten, the WASI targets [`wasm32-wasip1`](../wasm32-wasip1/maintainers-and-requirements.md),
[`wasm32-wasip2`](../wasm32-wasip2.md), and
[`wasm32-wasip3`](../wasm32-wasip3/maintainers-and-requirements.md), also provide access to the host
environment, support interop with C/C++ (and other languages), and support most
of the Rust standard library. While the WASI targets are portable across
different hosts (web and non-web), WASI has no standard way of accessing web
APIs, whereas Emscripten has the ability to run arbitrary JS from WASM and
access many web APIs.  If you are only targeting the web and need to access web
APIs, the `wasm32-unknown-emscripten` target may be preferable.

## Target maintainers

[@hoodmane](https://github.com/hoodmane)
[@juntyr](https://github.com/juntyr)

## Requirements

This target is cross-compiled. The Emscripten compiler toolchain `emcc` must be
installed to link WASM binaries for this target. You can install `emcc` using:

```sh
git clone https://github.com/emscripten-core/emsdk.git --depth 1
./emsdk/emsdk install 3.1.68
./emsdk/emsdk activate 3.1.68
source ./emsdk/emsdk_env.sh
```

Please refer to <https://emscripten.org/docs/getting_started/downloads.html> for
further details and instructions.

Source: [`wasm32-unknown-emscripten`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/wasm32-unknown-emscripten.html).
