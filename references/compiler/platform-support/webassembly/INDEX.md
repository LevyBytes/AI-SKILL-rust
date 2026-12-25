# WebAssembly targets

- Open when building WASI preview 1 modules, the target once named `wasm32-wasi`. [`wasm32-wasip1`](wasm32-wasip1/INDEX.md).
- Open when a WASI program needs threads and shared memory. [`wasm32-wasip1-threads`](wasm32-wasip1-threads/INDEX.md).
- Open when building components that use native async from WASI 0.3. [`wasm32-wasip3`](wasm32-wasip3/INDEX.md).
- Open when porting C, C++ and Rust code to the web with Emscripten. [`wasm32-unknown-emscripten`](wasm32-unknown-emscripten/INDEX.md).
- Open when compiling Rust for browsers or other hosts without WASI, often with `wasm-bindgen`. [`wasm32-unknown-unknown`](wasm32-unknown-unknown/INDEX.md).
- Open when building WASI preview 2 components with the component model: runtimes, `wasi-sdk`, tests and the matching `cfg`. [`wasm32-wasip2`](wasm32-wasip2.md).
- Open when building WebAssembly modules that make Linux system calls through WALI. [`wasm32-wali-linux-*`](wasm32-wali-linux.md).
- Open when a module built on `core` and `alloc` must use only WebAssembly 1.0, or when comparing this target with `-Ctarget-cpu=mvp`. [`wasm32v1-none`: maintainers, requirements and rationale relative to wasm32-unknown-unknown](wasm32v1-none-requirements-and-rationale.md).
- Open when listing the proposals this target leaves off, turning one on, or writing its `cfg`. [`wasm32v1-none`: conditionally compiling code, WebAssembly features and unwinding](wasm32v1-none-cfg-features-and-unwinding.md).
- Open when a module needs 64-bit memory addresses through the memory64 proposal. [`wasm64-unknown-unknown`](wasm64-unknown-unknown.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
