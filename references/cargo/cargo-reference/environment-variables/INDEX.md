# Environment variables

- Open when overriding the home directory, target directory, compiler, wrapper or compiler flags from the shell, or turning on `CARGO_LOG`. [Environment variables Cargo reads, such as `CARGO_HOME` and `RUSTFLAGS`](variables-cargo-reads.md).
- Open when looking up which variable stands for `build.jobs`, `http.proxy`, a profile setting or a registry token. [Configuration environment variables: the full `CARGO_*` list for config keys](configuration-variables.md).
- Open when code reads its own version, name, authors or manifest directory at compile time with `env!("CARGO_PKG_VERSION")`. [Environment variables Cargo sets for crates](variables-set-for-crates.md).
- Open when `env!("OUT_DIR")` fails inside `build.rs` because the value only exists while the script runs. [How to read build script variables with `std::env::var`](how-to-read-build-script-variables.md).
- Open when `build.rs` needs `OUT_DIR`, `TARGET`, `HOST`, `PROFILE`, `CARGO_FEATURE_*`, `CARGO_CFG_*` or `DEP_*`. [Variables set while a build script runs](variables-set-for-build-scripts.md).
- Open when an integration test has to start the package's own binary and needs its path from `CARGO_BIN_EXE_<name>`. [Environment variables Cargo sets for `cargo test`](variables-set-for-cargo-test.md).
- Open when a program named `cargo-foobar` must call back the same `cargo` or join its jobserver. [Environment variables Cargo sets for 3rd party subcommands](variables-set-for-subcommands.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
