# Cargo targets

- Open when a package holds `src/lib.rs` and one or more executables, or when an executable should use the library's public API. [Cargo targets: library and binaries](library-and-binaries.md).
- Open when adding a runnable sample program, or building an example as a library. [Examples: the `examples` directory](examples.md).
- Open when files in `tests/` compile to separate programs, share a common module or run the package's binary. [Tests: unit tests and integration tests as targets](tests.md).
- Open when setting up `cargo bench`, with the unstable `#[bench]` attribute or another harness. [Benchmarks: the `benches` directory](benchmarks.md).
- Open when a target needs another file or artifact name, or when single and double brackets are confusing. [Configuring a target: `[lib]` and `[[bin]]` tables with `name`, `path` and `edition`](target-tables-name-path-and-edition.md).
- Open when a target should be skipped by `cargo test`, `cargo bench` or `cargo doc`, or brings its own `main` for testing. [The `test`, `doctest`, `bench`, `doc` and `harness` fields of a target](test-doctest-bench-doc-and-harness.md).
- Open when a library should be built as `cdylib`, `staticlib` or `rlib`, or defines procedural macros. [The `crate-type`, `proc-macro` and unused `plugin` fields of a library target](crate-type-and-proc-macro.md).
- Open when a binary, example, test or benchmark should only be built if certain features are enabled. [The `required-features` field of a target](required-features.md).
- Open when Cargo finds a file as a target that it should not, or ignores one after a table was added. [Target auto-discovery and `autobins`, `autoexamples`, `autotests`, `autobenches`](target-auto-discovery.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
