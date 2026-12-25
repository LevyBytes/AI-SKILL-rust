# Testing suggestions with rustfix

## Rustfix Tests

If the lint you are working on is making use of structured suggestions,
[`rustfix`](https://github.com/rust-lang/cargo/tree/master/crates/rustfix) will apply the suggestions from the lint to the test file code and
compare that to the contents of a `.fixed` file.

Structured suggestions tell a user how to fix or re-write certain code that has
been linted with [`span_lint_and_sugg`](https://doc.rust-lang.org/beta/nightly-rustc/clippy_utils/diagnostics/fn.span_lint_and_sugg.html).

Should `span_lint_and_sugg` be used to generate a suggestion, but not all
suggestions lead to valid code, you can use the `//@no-rustfix` comment on top
of the test file, to not run `rustfix` on that file.

We'll talk about suggestions more in depth in a [later chapter](../emitting-lints/emitting-from-a-lint-pass.md).

Use `cargo bless` to automatically generate the `.fixed` file after running
the tests.

Source: [`writing_tests`](https://doc.rust-lang.org/1.100.1/clippy/development/writing_tests.html#rustfix-tests).
