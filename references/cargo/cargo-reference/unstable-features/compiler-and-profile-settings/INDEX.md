# Unstable: compiler and profile settings

- Open when `core`, `alloc` or `std` should be compiled from source with the project's own profile, or with other features. [`-Z build-std` and `-Z build-std-features`: compiling the standard library](build-std.md).
- Open when a crate graph is compiled twice because tests always unwind. [`-Z panic-abort-tests`: test harnesses with `panic=abort`](panic-abort-tests.md).
- Open when compiler flags should belong to one profile or one package instead of the environment. [Profile `rustflags` option](profile-rustflags.md).
- Open when a huge dependency is used only in small part and should compile faster. [Profile `hint-mostly-unused` option](profile-hint-mostly-unused.md).
- Open when one workspace member, such as a WebAssembly module, is always compiled for another platform. [`per-package-target`: `default-target` and `forced-target` keys](per-package-target.md).
- Open when a development profile or one package should be compiled with Cranelift. [`codegen-backend`: choosing the code generator per profile](codegen-backend.md).
- Open when a released binary should not contain the build machine's absolute paths. [Profile `trim-paths` option: values and limitations](trim-paths.md).
- Open when checking what each sanitized path becomes, or when C code compiled by `build.rs` still embeds local paths. [Remapping rules of `trim-paths` and its environment variables for build scripts](trim-paths-remapping-and-build-scripts.md).
- Open when a debugger cannot find sources of a binary with sanitized paths and `.trim-paths.json` should map them back. [Unremap files of `trim-paths` for GDB and LLDB](trim-paths-unremap-files.md).
- Open when a nightly release profile should use this panic strategy, set in the manifest or in `.cargo/config.toml`. [`panic-immediate-abort`: the `immediate-abort` value of the `panic` profile setting](panic-immediate-abort.md).
- Open when the target directory uses too much disk space because crate metadata is stored twice. [`-Z embed-metadata=no`: smaller `rlib` and `dylib` files](embed-metadata.md).
- Open when building for a platform described in your own `my-target.json`. [`-Z json-target-spec`: custom target files for `--target`](json-target-spec.md).
- Open when compiler warnings should take the package's declared minimum toolchain into account. [`-Z hint-msrv`: lints that respect `rust-version`](hint-msrv.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
