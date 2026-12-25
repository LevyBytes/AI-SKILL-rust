# Clippy

[Area overview](README.md).

- Open when `cargo clippy` is missing from a toolchain, for example after a minimal rustup profile. [Installing Clippy](installation.md).
- Open when comparing `clippy::all`, `pedantic`, `restriction`, `nursery` and `cargo` in one table, with which ones warn, deny or stay off. [Clippy: lint categories and their default levels](lint-categories-and-default-levels.md).
- Open when asking what kind of code each default group catches, or whether a default lint should be denied or allowed. [Lint groups on by default: correctness, suspicious, complexity, perf and style](lint-groups-on-by-default.md).
- Open when deciding whether to enable a group that is off by default, or wondering why an old lint name still compiles. [Opt-in lint groups: pedantic, restriction, cargo and nursery, with deprecated lints](opt-in-and-deprecated-lint-groups.md).
- Open when running `cargo clippy` or `clippy-driver`, setting lint levels, failing on warnings or applying fixes. [Running Clippy](usage/INDEX.md).
- Open when changing how Clippy behaves for a project: `clippy.toml`, lint levels in `Cargo.toml`, the MSRV or one lint's options. [Configuring Clippy](configuration/INDEX.md).
- Open when Clippy prints a lint name and its meaning, default level, example, fix or options are needed. [Every Clippy lint](lint-list/INDEX.md).
- Open when running Clippy on GitHub Actions, GitLab CI or Travis CI. [Clippy in continuous integration](continuous-integration/INDEX.md).
- Open when a library's own formatting macro or a type with an important `Drop` should be linted correctly in its users' code. [`#[clippy::format_args]` and `#[clippy::has_significant_drop]` for crate authors](attributes-for-crate-authors.md).
- Open when changing Clippy itself: writing, testing and emitting a lint, inspecting types and macros, or maintaining the project. [Developing Clippy](development/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
