# UI tests: compare modes and their output files

[Compare modes](../compare-modes.md) can be used to run all tests with
different flags from what they are normally compiled with.
In some cases, this might result in different output from the compiler.
To support this, different
output files can be saved which contain the output based on the compare mode.

For example, when using the Polonius mode, a test `foo.rs` will first look for
expected output in `foo.polonius.stderr`, falling back to the usual `foo.stderr` if not found.
This is useful as different modes can sometimes result in different diagnostics and behavior.
This can help track which tests have
differences between the modes, and to visually inspect those diagnostic differences.

If in the rare case you encounter a test that has different behavior, you can
run something like the following to generate the alternate stderr file:

```sh
./x test tests/ui --compare-mode=polonius --bless
```

Currently none of the compare modes are checked in CI for UI tests.

Source: [`ui`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/ui.md#compare-modes).
