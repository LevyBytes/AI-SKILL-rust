# UI tests: introduction and general structure of a test

## UI tests

UI tests are a particular [test suite](../test-suites.md) of compiletest.

## Introduction

The tests in [`tests/ui`](https://github.com/rust-lang/rust/blob/HEAD/tests/ui) are a collection of general-purpose tests which
primarily focus on validating the console output of the compiler, but can be
used for many other purposes.
For example, tests can also be configured to [run
the resulting program](pass-fail-expectations.md) to verify its behavior.

For a survey of each subdirectory's purpose under `tests/ui`, consult the
[README.md](https://github.com/rust-lang/rust/tree/HEAD/tests/ui/README.md).
This is useful if you write a new test, and are looking for a category to place it in.

If you need to work with `#![no_std]` cross-compiling tests, consult the
[`minicore` test auxiliary](../minicore-core-stubs.md) chapter.

## General structure of a test

A test consists of a Rust source file located in the `tests/ui` directory.
**Tests must be placed in the appropriate subdirectory** based on their purpose
and testing category - placing tests directly in `tests/ui` is not permitted.

Compiletest will use `rustc` to compile the test, and compare the output against
the expected output which is stored in a `.stdout` or `.stderr` file located next to the test.
See [Output comparison](output-comparison.md) for more.

Additionally, errors and warnings should be annotated with comments within the source file.
See [Error annotations](error-annotations.md) for more.

Compiletest [directives](../test-directives/directive-syntax-and-listing.md) in the form of special comments prefixed
with `//@` control how the test is compiled and what the expected behavior is.

Tests are expected to fail to compile, since most tests are testing compiler errors.
You can change that behavior with a directive, see [Controlling
pass/fail expectations](pass-fail-expectations.md).

By default, a test is built as an executable binary.
If you need a different crate type, you can use the `#![crate_type]` attribute to set it as needed.

Source: [`ui`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/ui.md).
