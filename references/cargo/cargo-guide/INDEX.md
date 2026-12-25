# Cargo guide

This guide will give you all that you need to know about how to use Cargo to
develop Rust packages.

- Open when explaining how a package manager with conventions replaces hand-written compiler invocations. [Why Cargo exists: what it adds over calling `rustc` directly](why-cargo-exists.md).
- Open when starting a binary or library project and looking at the generated `Cargo.toml`, `src/main.rs` and the debug and release builds. [Creating a new package with `cargo new`](creating-a-new-package.md).
- Open when a repository was just cloned and its dependencies have to be fetched and built. [Working on an existing Cargo package](working-on-an-existing-package.md).
- Open when listing a library such as `regex` under `[dependencies]` for the first time, using it in code, or moving to newer versions with `cargo update`. [Dependencies from crates.io: adding and updating them](adding-and-updating-dependencies.md).
- Open when deciding in which directory a file belongs so that Cargo finds it, or how to name a multi-file binary or test. [Package layout: where source files, binaries, tests, examples and benches go](package-layout.md).
- Open when unsure which of the two files to edit or commit, or when two people get different builds because a Git dependency has no `rev`. [`Cargo.toml` vs `Cargo.lock`: what each one holds](cargo-toml-and-cargo-lock.md).
- Open when a dependency given only by repository URL must build from the same revision on every machine until `cargo update` runs. [How `Cargo.lock` pins a Git dependency to one commit](cargo-lock-and-git-dependencies.md).
- Open when deciding between tests in `src` and in `tests/`, or when running only the tests that match a name. [Tests: running unit, documentation and integration tests with `cargo test`](tests.md).
- Open when a CI service must build and test a package, check it against the newest dependencies, verify its `rust-version` or fail on warnings. [Continuous integration for Cargo packages](continuous-integration/INDEX.md).
- Open when uploading a crate for the first time, releasing a new version, yanking a broken one or sharing ownership. [Publishing on crates.io](publishing-on-crates-io/INDEX.md).
- Open when compile times or rebuilds are too slow and settings, linker, codegen backend or dependencies could be changed. [Optimizing build performance](build-performance/INDEX.md).
- Open when moving `CARGO_HOME`, choosing which of its directories to cache in CI, vendoring dependencies or clearing the download cache. [Cargo home: the files and directories in `~/.cargo`](cargo-home.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).

Source: [`guide`](https://doc.rust-lang.org/1.100.1/cargo/guide/index.html).
