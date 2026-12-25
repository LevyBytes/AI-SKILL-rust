# Adding new tests: which kind to add

**In general, we expect every PR that fixes a bug in rustc to come accompanied
by a regression test of some kind.** This test should fail in `main` but pass
after the PR.
These tests are really useful for preventing us from repeating the
mistakes of the past.

The first thing to decide is which kind of test to add.
This will depend on the nature of the change and what you want to exercise.
Here are some rough guidelines:

- The majority of compiler tests are done with [compiletest](../compiletest/what-compiletest-does.md).
  - The majority of compiletest tests are [UI](../compiletest/ui-tests/what-ui-tests-check-and-their-files.md) tests in the [`tests/ui`](https://github.com/rust-lang/rust/tree/HEAD/tests/ui/)
    directory.
- Changes to the standard library are usually tested within the standard library
  itself.
  - The majority of standard library tests are written as doctests, which
    illustrate and exercise typical API behavior.
  - Additional [unit tests](../package-tests.md) should go in
    `library/${crate}/tests` (where `${crate}` is usually `std`).
  - Tests for the `alloc` or `core` crates must go in separate crates: `alloctests` or `coretests` respectively.
    - NOTE: That when adding unit tests for unstable features the `#![feature(...)]`
      declaration must be added to `library/${crate}tests/tests/lib.rs` and not to
      `library/${crate}tests/lib.rs`.
- If the code is part of an isolated system, and you are not testing compiler
  output, consider using a [unit or integration test](../package-tests.md).
- Need to run rustdoc?
  Prefer a `rustdoc` or `rustdoc-ui` test.
  Occasionally you'll need `rustdoc-js` as well.
- Other compiletest test suites are generally used for special purposes:
  - Need to run gdb or lldb?
    Use the `debuginfo` test suite.
  - Need to inspect LLVM IR or MIR IR?
    Use the `codegen` or `mir-opt` test suites.
  - Need to inspect the resulting binary in some way?
    Or if all the other test suites are too limited for your purposes?
    Then use `run-make`.
    - Use `run-make-cargo` if you need to exercise in-tree `cargo` in conjunction
      with in-tree `rustc`.
  - Check out the [compiletest](../compiletest/what-compiletest-does.md) chapter for more specialized test suites.

After deciding on which kind of test to add, see [best
practices](../best-practices/writing-for-the-next-contributor.md) for guidance on how to author tests that are easy
to work with that stand the test of time (i.e. if a test fails or need to be
modified several years later, how can we make it easier for them?).

Source: [`adding`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/adding.md).
