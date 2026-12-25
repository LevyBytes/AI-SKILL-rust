# Changing how tests compile: `--compiletest-rustc-args`, `--pass` and `--compare-mode`

## Passing arguments to `rustc` when running tests

It can sometimes be useful to run some tests with specific compiler arguments,
without using `RUSTFLAGS` (during development of unstable features, with `-Z` flags, for example).

This can be done with `./x test`'s `--compiletest-rustc-args` option, to pass
additional arguments to the compiler when building the tests.

## Passing `--pass $mode`

Pass UI tests now have three modes, `check-pass`, `build-pass` and `run-pass`.
When `--pass $mode` is passed, these tests will be forced to run under the given
`$mode` unless the directive `//@ no-pass-override` exists in the test file.
For example, you can run all the tests in `tests/ui` as `check-pass`:

```text
./x test tests/ui --pass check
```

By passing `--pass $mode`, you can reduce the testing time.
For each mode, please see [Controlling pass/fail
expectations](../compiletest/ui-tests/pass-fail-expectations.md).

## Running tests with different "compare modes"

UI tests may have different output depending on certain "modes" that the compiler is in.
For example, when using the Polonius mode, a test `foo.rs` will
first look for expected output in `foo.polonius.stderr`, falling back to the
usual `foo.stderr` if not found.
The following will run the UI test suite in Polonius mode:

```text
./x test tests/ui --compare-mode=polonius
```

See [Compare modes](../compiletest/compare-modes.md) for more details.

Source: [`running`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/running.md#passing-arguments-to-rustc-when-running-tests).
