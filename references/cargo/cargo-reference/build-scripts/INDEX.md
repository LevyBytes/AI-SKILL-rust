# Build scripts

- Open when adding a `build.rs` for the first time, or asking when Cargo compiles and runs it. [Build scripts: what `build.rs` is for and the life cycle of a build script](overview-and-life-cycle.md).
- Open when a script has to find out its package, features or target, or when `cfg!` in `build.rs` reports the host instead of the target. [Inputs to the build script: environment variables and the working directory](inputs.md).
- Open when a build script prints a line for Cargo to act on: link flags, library paths, `cfg` values, environment variables, warnings or errors. [Build script output: the `cargo::` instructions](output-instructions/INDEX.md).
- Open when a build script runs on every build, or does not run again after an input file or variable changed. [Change detection: `cargo::rerun-if-changed` and `cargo::rerun-if-env-changed`](change-detection.md).
- Open when `build.rs` cannot find a crate listed under `[dependencies]`, or needs one such as `cc`. [Build dependencies: crates that a build script uses](build-dependencies.md).
- Open when writing a build script from a worked example: code generation, C code, system libraries or conditional compilation. [Build script examples](examples/INDEX.md).
- Open when a package declares the native library it links, or reads `DEP_` variables set by a dependency's script. [The `links` manifest key and passing metadata between build scripts](links-key-and-metadata.md).
- Open when naming or splitting a crate that links `libfoo` and only declares its functions, apart from a safe wrapper. [`*-sys` packages: conventions for crates that bind a system library](sys-packages.md).
- Open when a `links` library is prebuilt and its flags should be supplied by hand so that the script never runs. [Overriding build scripts from `config.toml`](overriding-build-scripts.md).
- Open when a script starts its own compiler processes or threads and must respect `--jobs`. [Jobserver: sharing Cargo's parallel job limit with a build script](jobserver.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
