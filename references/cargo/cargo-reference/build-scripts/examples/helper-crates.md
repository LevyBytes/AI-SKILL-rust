# Build script examples and helper crates such as `bindgen`, `cc` and `pkg-config`

The following sections illustrate some examples of writing build scripts.

Some common build script functionality can be found via crates on [crates.io](https://crates.io/).
Check out the [`build-dependencies`
keyword](https://crates.io/keywords/build-dependencies) to see what is
available. The following is a sample of some popular crates[^†]:

* [`bindgen`](https://crates.io/crates/bindgen) --- Automatically generate Rust
  FFI bindings to C libraries.
* [`cc`](https://crates.io/crates/cc) --- Compiles C/C++/assembly.
* [`pkg-config`](https://crates.io/crates/pkg-config) --- Detect system
  libraries using the `pkg-config` utility.
* [`cmake`](https://crates.io/crates/cmake) --- Runs the `cmake` build tool to build a native library.
* [`autocfg`](https://crates.io/crates/autocfg),
  [`rustc_version`](https://crates.io/crates/rustc_version),
  [`version_check`](https://crates.io/crates/version_check) --- These crates
  provide ways to implement conditional compilation based on the current
  `rustc` such as the version of the compiler.

[^†]: This list is not an endorsement. Evaluate your dependencies to see which is right for your project.

Source: [`build-script-examples`](https://doc.rust-lang.org/1.100.1/cargo/reference/build-script-examples.html).
