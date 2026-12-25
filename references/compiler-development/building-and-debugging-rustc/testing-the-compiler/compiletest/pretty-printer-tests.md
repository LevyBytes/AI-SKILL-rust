# Pretty-printer tests in `tests/pretty`

The tests in [`tests/pretty`](https://github.com/rust-lang/rust/tree/HEAD/tests/pretty) exercise the "pretty-printing" functionality of `rustc`.
The `-Z unpretty` CLI option for `rustc` causes it to translate the
input source into various different formats, such as the Rust source after macro expansion.

The pretty-printer tests have several [directives](test-directives/directive-syntax-and-listing.md) described below.
These commands can significantly change the behavior of the test,
but the default behavior without any commands is to:

1. Run `rustc -Zunpretty=normal` on the source file.
2. Run `rustc -Zunpretty=normal` on the output of the previous step.
3. The output of the previous two steps should be the same.
4. Run `rustc -Zno-codegen` on the output to make sure that it can type check
   (similar to `cargo check`).

If any of the commands above fail, then the test fails.

The directives for pretty-printing tests are:

- `pretty-mode` specifies the mode pretty-print tests should run in (that is,
  the argument to `-Zunpretty`).
  The default is `normal` if not specified.
- `pretty-compare-only` causes a pretty test to only compare the pretty-printed
  output (stopping after step 3 from above).
  It will not try to compile the expanded output to type check it.
  This is needed for a pretty-mode that does not expand to valid Rust,
  or for other situations where the expanded output cannot be compiled.
- `pp-exact` is used to ensure a pretty-print test results in specific output.
  If specified without a value,
  then it means the pretty-print output should match the original source.
  If specified with a value, as in `//@ pp-exact:foo.pp`,
  it will ensure that the pretty-printed output matches the
  contents of the given file.
  Otherwise, if `pp-exact` is not specified, then
  the pretty-printed output will be pretty-printed one more time,
  and the output of the two pretty-printing rounds will be compared to ensure that the
  pretty-printed output converges to a steady state.

Source: [`compiletest`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/compiletest.md#pretty-printer-tests).
