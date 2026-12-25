# Cargo reference

The reference covers the details of various areas of Cargo.

- Open when writing `Cargo.toml` and needing the meaning of a `[package]` field, a target table, `[lints]`, `[hints]` or `[badges]`. [The manifest format](the-manifest-format/INDEX.md).
- Open when several packages share one repository, lock file and target directory, or inherit fields, dependencies or lints. [Workspaces](workspaces/INDEX.md).
- Open when writing or debugging `[dependencies]`: version requirements, Git and path sources, platforms, renaming, overrides, resolution and vendoring. [Specifying dependencies](specifying-dependencies/INDEX.md).
- Open when code or dependencies should be optional: defining features, enabling them for a package or a dependency, and understanding which ones end up in a build. [Features](features/INDEX.md).
- Open when compiler settings differ between development and release builds: optimization, debug info, LTO, panic strategy, custom profiles or per-package overrides. [Profiles](profiles/INDEX.md).
- Open when changing Cargo's behavior outside the manifest: where config files live and which one wins, or what one key such as `build.rustflags`, `net.offline` or `target.<tuple>.linker` does. [Configuration with `.cargo/config.toml`](configuration/INDEX.md).
- Open when a variable changes how Cargo runs, or when code, a build script, a test or a subcommand reads a variable that Cargo sets. [Environment variables](environment-variables/INDEX.md).
- Open when a package needs `build.rs`: generating code, compiling or linking C libraries, passing flags to `rustc` or controlling when the script runs again. [Build scripts](build-scripts/INDEX.md).
- Open when an IDE, script or build system integrates with Cargo through JSON output, or when writing a `cargo-` subcommand. [External tools](external-tools/INDEX.md).
- Open when working with a package registry other than crates.io: using it, publishing to it, storing its token, writing a credential provider or running one. [Registries](registries/INDEX.md).
- Open when deciding whether a change to a published crate needs a major or a minor version: public items, types, traits, generics, functions, features or the supported toolchain. [SemVer compatibility](sem-ver-compatibility/INDEX.md).
- Open when Cargo itself warns about a manifest with a `cargo::` lint, or when setting levels in `[lints.cargo]`. [Cargo lints](lints/INDEX.md).
- Open when using or evaluating a nightly-only Cargo flag, manifest key or config key, or checking whether an old `-Z` flag has been stabilized or removed. [Unstable features](unstable-features/INDEX.md).
- Open when looking for where a compiled binary, example or documentation ends up on disk, or when changing that location. [Build cache: the layout of the `target` and build directories](build-cache.md).
- Open when an external build system such as Make has to know which sources would require running Cargo again. [Dep-info files: the `.d` files beside build artifacts](dep-info-files.md).
- Open when several projects compile the same dependencies and `RUSTC_WRAPPER` could reuse the results. [Shared cache across workspaces with `sccache`](shared-cache-with-sccache.md).
- Open when `-p` is ambiguous because two versions or sources of a crate exist, or when writing a spec such as `regex@1.4.3`. [Package ID specifications: naming one package in a dependency graph](package-id-specifications.md).
- Open when a build ends with a notice that packages contain code a later Rust version will reject, and `cargo report` should show it. [Future incompat report for dependencies](future-incompat-report.md).
- Open when finding out which crates slow a compilation down and how well it runs in parallel, from the HTML report and its graphs. [Reporting build timings with `--timings`](reporting-build-timings.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).

Source: [`reference`](https://doc.rust-lang.org/1.100.1/cargo/reference/index.html).
