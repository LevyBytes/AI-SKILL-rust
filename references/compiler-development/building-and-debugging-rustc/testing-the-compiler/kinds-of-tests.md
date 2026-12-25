# Testing the compiler: kinds of tests run by `./x test`

## Testing the compiler

The Rust project runs a wide variety of different tests,
orchestrated by the build system (`./x test`).
This section gives a brief overview of the different testing tools.
Subsequent chapters dive into [running tests](running-tests/whole-test-collection.md) and [adding new tests](adding-new-tests/choosing-a-kind-of-test.md).

## Kinds of tests

There are several kinds of tests to exercise things in the Rust distribution.
Almost all of them are driven by `./x test`, with some exceptions noted below.

## Compiletest

The main test harness for testing the compiler itself is a tool called [compiletest](compiletest/what-compiletest-does.md).

[compiletest](compiletest/what-compiletest-does.md) supports running different styles of tests,
organized into *test suites*.
A *test mode* may provide common presets/behavior for a set of *test suites*.
[compiletest](compiletest/what-compiletest-does.md)-supported tests are located in the [`tests`](https://github.com/rust-lang/rust/tree/HEAD/tests) directory.

The [Compiletest chapter](compiletest/what-compiletest-does.md) goes into detail on how to use this tool.

> Example: `./x test tests/ui`

## Ecosystem testing

Rust tests integration with real-world code to catch regressions and make
informed decisions about the evolution of the language.
There are several kinds of ecosystem tests, including Crater.
See the [Ecosystem testing chapter](ecosystem-testing/testing-methods.md) for more details.

## Performance testing

A separate infrastructure is used for testing and tracking performance of the compiler.
See the [Performance testing chapter](performance-testing.md) for more details.

## Codegen backend testing

See [Codegen backend testing](cranelift-and-gcc-backends-in-ci.md).

## Miscellaneous information

There are some other useful testing-related info at [Misc info](rustc-bootstrap-and-stability.md).

## Further reading

The following blog posts may also be of interest:

- brson's classic ["How Rust is tested"](https://brson.github.io/2017/07/10/how-rust-is-tested)

Source: [`intro`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/intro.md).
