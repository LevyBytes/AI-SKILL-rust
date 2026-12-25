# Controlling pass/fail expectations: `check-*`, `build-*` and `run-*` directives

By default, a UI test is expected to **generate a compile error** because most
of the tests are checking for invalid input and error diagnostics.
However, you can also make UI tests where compilation is expected to succeed, and you can
even run the resulting program.
Just add one of the following [directives](../test-directives/directive-syntax-and-listing.md):

- Pass directives:
  - `//@ check-pass` - compilation should succeed but skip codegen
    (which is expensive and isn't supposed to fail in most cases).
  - `//@ build-pass` - compilation and linking should succeed but do
    not run the resulting binary.
  - `//@ run-pass` - compilation should succeed and running the resulting
    binary should make it exit with code 0 which indicates success.
- Fail directives:
  - `//@ check-fail` - compilation should fail (the codegen phase is skipped).
    This is the default for UI tests.
  - `//@ build-fail` - compilation should fail during the codegen phase.
    This will run `rustc` twice:
    - First time is to ensure that the compile succeeds without the codegen phase
    - Second time is to ensure that the full compile fails
  - `//@ run-fail` - compilation should succeed, but running the resulting
    binary should make it exit with a code in the range `1..=127` which
    indicates regular failure.
    On targets without unwind support, crashes are also accepted.
  - `//@ run-crash` - compilation should succeed, but running the resulting
    binary should fail with a crash.
    Crashing is defined as "not exiting with a code in the range `0..=127`".
    - Example on Linux: Termination by `SIGABRT` or `SIGSEGV`.
    - Example on Windows: Exiting with the code for `STATUS_ILLEGAL_INSTRUCTION` (`0xC000001D`).
  - `//@ run-fail-or-crash` - compilation should succeed, but running the
    resulting binary should either `run-fail` or `run-crash`.
    Useful if a test crashes on some targets but just fails on others.

For `run-pass`, `run-fail`, `run-crash`, and `run-fail-or-crash` tests,
the output of the program itself is not checked by default.

If you want to check the output of running the program, include the `check-run-results` directive.
This will check for a `.run.stderr` and
`.run.stdout` files to compare against the actual output of the program.

Tests with the `*-pass` directives can be overridden with the `--pass` command-line option:

```sh
./x test tests/ui --pass check
```

The `--pass` option only affects UI tests.
Using `--pass check` can run the UI
test suite much faster (roughly twice as fast on my system), though obviously
not exercising as much.

The `no-pass-override` directive can be used to ignore the `--pass` CLI flag if the
test won't work properly with that override.

Source: [`ui`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/ui.md#controlling-passfail-expectations).
