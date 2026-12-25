# Cargo build commands

- Open when compiling a package and its dependencies: choosing packages, targets, features and profiles, or where the artifacts go. [`cargo build` command](cargo-build/INDEX.md).
- Open when looking for compile errors faster than with a full build, without producing a binary. [`cargo check` command](cargo-check/INDEX.md).
- Open when starting a binary or example of a package and passing it arguments. [`cargo run` command](cargo-run/INDEX.md).
- Open when running unit, integration or documentation tests: filtering by name, choosing targets, or showing hidden output. [`cargo test` command](cargo-test/INDEX.md).
- Open when running benchmarks: filtering by name, choosing targets, or only compiling them. [`cargo bench` command](cargo-bench/INDEX.md).
- Open when building HTML documentation for a package and its dependencies, or opening it in a browser. [`cargo doc` command](cargo-doc/INDEX.md).
- Open when applying the compiler's suggestions to source code, or migrating a package to the next edition. [`cargo fix` command](cargo-fix/INDEX.md).
- Open when deleting the `target` directory, or only its release output, to free space or force a rebuild. [`cargo clean` command with `--package`, `--workspace`, `--dry-run`, `--doc`, `--release`, `--profile` and `--target`](cargo-clean-command.md).
- Open when downloading every dependency ahead of time so that later Cargo commands work offline. [`cargo fetch` command with `--target`](cargo-fetch-command.md).
- Open when passing extra compiler flags to one target of a package, or overriding its crate type. [`cargo rustc` command](cargo-rustc/INDEX.md).
- Open when passing extra flags to the documentation tool for one target of a package. [`cargo rustdoc` command](cargo-rustdoc/INDEX.md).
- Open when giving `cargo clean` and `cargo fetch` an option that means the same for other commands, such as `--manifest-path`, `--locked`, `--offline` and `--frozen`. [Options shared by Cargo commands](../shared-options/INDEX.md).
- Open when linting, formatting or interpreting a crate and Cargo reports that there is no such command, because the component is not installed. [`cargo clippy`, `cargo fmt` and `cargo miri` commands: optional components of the toolchain](cargo-clippy-fmt-and-miri-commands.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).

Source: [`build-commands`](https://doc.rust-lang.org/1.100.1/cargo/commands/build-commands.html).
