# Build script examples

- Open when a common task in `build.rs` might already be solved by a published library. [Build script examples and helper crates such as `bindgen`, `cc` and `pkg-config`](helper-crates.md).
- Open when `build.rs` has to write a Rust source file into `OUT_DIR` before the crate compiles, and a minimal package shows how. [Code generation: generating code in a build script](generating-code.md).
- Open when pulling a generated file in with `include!`, or asking why a script must not write into the source tree and how to handle generated files that are checked in. [Code generation: how generated code reaches `OUT_DIR` and is included in the crate](including-generated-code.md).
- Open when a script calls `gcc` and `ar` itself, or when asking why that is not portable and fails for cross compilation. [Building a native library: compiling C code by calling `gcc`](compiling-c-code-by-hand.md).
- Open when a package bundles `.c` files that must compile on several platforms or for a cross compiled target. [Building a native library: compiling C code with the `cc` crate](compiling-c-code-with-the-cc-crate.md).
- Open when a crate should find an installed library such as zlib and link it instead of building it. [Linking to system libraries with `pkg-config`](linking-to-system-libraries.md).
- Open when your own C code needs headers or link settings that a dependency's script already found. [Using another `sys` crate: reading metadata from `libz-sys`](using-another-sys-crate.md).
- Open when a script must choose by operating system, architecture or target features while cross compiling. [Reading target configuration from `CARGO_CFG_*` variables](reading-target-configuration.md).
- Open when a script should emit `rustc-cfg` lines so that the code supports several releases of the same system library. [Conditional compilation by detected library version, after `openssl-sys`](conditional-compilation.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
