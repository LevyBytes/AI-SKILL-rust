# Test suites under `tests/` and their purpose

All of the tests are in the [`tests`](https://github.com/rust-lang/rust/blob/HEAD/tests) directory.
The tests are organized into "suites", with each suite in a separate subdirectory.
Each test suite behaves a little differently,
with different compiler behavior and different checks for correctness.
For example, the [`tests/incremental`](https://github.com/rust-lang/rust/tree/7b42543/tests/incremental) directory contains tests for incremental compilation.
The various suites are defined in
[`src/tools/compiletest/src/common.rs`](https://github.com/rust-lang/rust/tree/HEAD/src/tools/compiletest/src/common.rs) in the `pub enum Mode` declaration.

The following test suites are available, with links for more information:

## Compiler-specific test suites

| Test suite                                | Purpose                                                                                                             |
|-------------------------------------------|---------------------------------------------------------------------------------------------------------------------|
| [`ui`](ui-tests/what-ui-tests-check-and-their-files.md)                             | Check the stdout/stderr snapshots from the compilation and/or running the resulting executable                      |
| `ui-fulldeps`                             | `ui` tests which require a linkable build of `rustc` (such as using `extern crate rustc_span;` or used as a plugin) |
| [`pretty`](pretty-printer-tests.md)         | Check pretty printing                                                                                               |
| [`incremental`](incremental-tests.md)       | Check incremental compilation behavior                                                                              |
| [`debuginfo`](debuginfo-tests.md)           | Check debuginfo generation running debuggers                                                                        |
| [`codegen-*`](codegen-tests.md)             | Check code generation                                                                                               |
| [`codegen-units`](codegen-units-tests.md)   | Check codegen unit partitioning                                                                                     |
| [`assembly`](assembly-tests.md)             | Check assembly output                                                                                               |
| [`mir-opt`](mir-opt-tests.md)               | Check MIR generation and optimizations                                                                              |
| [`coverage`](coverage-tests.md)             | Check coverage instrumentation                                                                                      |
| [`coverage-run-rustdoc`](coverage-tests.md) | `coverage` tests that also run instrumented doctests                                                                |
| [`crashes`](crash-tests.md)               | Check that the compiler ICEs/panics/crashes on certain inputs to catch accidental fixes                             |

## General purpose test suite

[`run-make`](run-make-and-build-std-tests.md#run-make-tests) are general purpose tests using Rust programs.

## The build-std test suite

[`build-std`](run-make-and-build-std-tests.md#build-std-tests) tests that -Zbuild-std works.

## Rustdoc test suites

| Test suite                           | Purpose                                                                  |
|--------------------------------------|--------------------------------------------------------------------------|
| [`rustdoc-html`](../../../high-level-compiler-architecture/rustdoc-internals/test-suites/rustdoc-html-directives.md)      | Check HTML output of `rustdoc`                                           |
| [`rustdoc-gui`](../../../high-level-compiler-architecture/rustdoc-internals/test-suites/rustdoc-gui.md)   | Check `rustdoc`'s GUI using a web browser                                |
| [`rustdoc-js`](../../../high-level-compiler-architecture/rustdoc-internals/test-suites/rustdoc-js-search-tests.md)     | Check `rustdoc`'s search engine and index                                |
| [`rustdoc-js-std`](../../../high-level-compiler-architecture/rustdoc-internals/test-suites/rustdoc-js-search-tests.md) | Check `rustdoc`'s search engine and index on the std library docs        |
| [`rustdoc-json`](../../../high-level-compiler-architecture/rustdoc-internals/test-suites/rustdoc-json.md) | Check JSON output of `rustdoc`                                           |
| `rustdoc-ui`                         | Check terminal output of `rustdoc` ([see also](ui-tests/what-ui-tests-check-and-their-files.md))                   |

`ui/rustdoc/` also contains some rustdoc-specific tests.
These tests ensure that certain lints that are emitted as part of executing rustdoc
are also run when executing rustc.

`run-make/rustdoc/` contains run-make tests pertaining to rustdoc.

Source: [`compiletest`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/compiletest.md#test-suites).
