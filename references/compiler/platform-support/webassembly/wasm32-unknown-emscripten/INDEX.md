# `wasm32-unknown-emscripten`

- Open when deciding whether Emscripten fits better than `wasm32-unknown-unknown`, or installing `emcc`. [`wasm32-unknown-emscripten`: maintainers and requirements](maintainers-and-requirements.md).
- Open when adding the target with `rustup`, configuring `bootstrap.toml`, or running tests with `node`. [`wasm32-unknown-emscripten`: building and testing](building-and-testing.md).
- Open when the Emscripten version or linker flags differ from those used for the shipped `std`. [`wasm32-unknown-emscripten`: Emscripten ABI Compatibility](abi-compatibility.md).
- Open when code must differ between Emscripten and other WebAssembly targets, or a feature must match what `emcc` links. [`wasm32-unknown-emscripten`: conditionally compiling code and enabled WebAssembly features](cfg-and-web-assembly-features.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
