# Interoperability with C

- Open when matching integer, string and `void` types between the languages, or combining Cargo with make or CMake. [Interoperability: `core::ffi` and C types](types-shared-with-c.md).
- Open when a C header must be translated into `extern "C"` items by hand or with `bindgen`. [A little C with your Rust: Defining the interface](defining-the-interface.md).
- Open when C sources should be compiled by `build.rs` with the `cc` crate or by an existing build system. [A little C with your Rust: Building your C/C++ code](building-your-c-cpp-code.md).
- Open when a Rust crate should become a `staticlib` or `cdylib` for a C program. [A little Rust with your C: Setting up a project and Building a `C` API](building-a-c-api.md).
- Open when the C side needs a header and must find the built library. [Linking and greater project context: headers from `cbindgen`](linking-and-greater-project-context.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
