# Compiletest: introduction

`compiletest` is the main test harness of the Rust test suite.
It allows test authors to organize large numbers of tests (the Rust compiler has many thousands),
efficient test execution (parallel execution is supported), and
allows the test author to configure behavior and expected results of both
individual and groups of tests.

> **Note for macOS users**
>
> For macOS users, `SIP` (System Integrity Protection) [may consistently check
> the compiled binary by sending network requests to Apple](https://rust-lang.zulipchat.com/#narrow/stream/182449-t-compiler.2Fhelp/topic/.E2.9C.94.20Is.20there.20any.20performance.20issue.20for.20MacOS.3F), so you may
> get a huge performance degradation when running tests.
>
> You can resolve it by tweaking the following settings: `Privacy & Security -> Developer Tools -> Add Terminal (Or VsCode, etc.)`.

`compiletest` may check test code for compile-time or run-time success/failure.

Tests are typically organized as a Rust source file with annotations in comments
before and/or within the test code.
These comments serve to direct `compiletest` on if or how to run the test,
what behavior to expect, and more.
See [directives](test-directives/directive-syntax-and-listing.md) and the test suite documentation below for more details
on these annotations.

See the [Adding new tests](../adding-new-tests/choosing-a-kind-of-test.md) and [Best practices](../best-practices/writing-for-the-next-contributor.md)
chapters for a tutorial on creating a new test and advice on writing a good test,
and the [Running tests](../running-tests/whole-test-collection.md) chapter on how to run the test suite.

Arguments can be passed to compiletest using `--test-args` or by placing them after `--`, e.g.

- `x test --test-args --force-rerun`
- `x test -- --force-rerun`

Additionally, bootstrap accepts several common arguments directly, e.g.

`x test --no-capture --force-rerun --run --pass`.

Compiletest itself tries to avoid running tests when the artifacts that are
involved (mainly the compiler) haven't changed.
You can use `x test --test-args --force-rerun` to rerun a test even when none of the inputs have changed.

Source: [`compiletest`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/compiletest.md).
