# Suggestions that `cargo clippy --fix` can apply

## Suggestions: Automatic fixes

Some lints know what to change in order to fix the code. For example, the lint
[`range_plus_one`](../../lint-list/collections-slices-and-ranges/range-plus-one-lint.md) warns for ranges where the user wrote `x..y + 1` instead of using an [inclusive range](../../../core/ops/ranges/range-inclusive-struct/range-inclusive-struct.md) (`x..=y`). The fix to
this code would be changing the `x..y + 1` expression to `x..=y`. **This is
where suggestions come in**.

A suggestion is a change that the lint provides to fix the issue it is linting.
The output looks something like this (from the example earlier):

```text
error: an inclusive range would be more readable
  --> tests/ui/range_plus_minus_one.rs:37:14
   |
LL |     for _ in 1..1 + 1 {}
   |              ^^^^^^^^ help: use: `1..=1`
```

### Applicability

**Not all suggestions are always right**, some of them require human
supervision, that's why we have [Applicability](https://doc.rust-lang.org/beta/nightly-rustc/rustc_errors/enum.Applicability.html).

Applicability indicates confidence in the correctness of the suggestion, some
are always right (`Applicability::MachineApplicable`), but we use
`Applicability::MaybeIncorrect` and others when talking about a suggestion that
may be incorrect.

### Example

The same lint `LINT_NAME` but that emits a suggestion would look something like this:

```rust
impl<'tcx> LateLintPass<'tcx> for LintName {
    fn check_expr(&mut self, cx: &LateContext<'tcx>, expr: &'tcx Expr<'_>)  {
        // Imagine that `some_lint_expr_logic` checks for requirements for emitting the lint
        if some_lint_expr_logic(expr) {
            span_lint_and_then( // < Note this change
                cx,
                LINT_NAME,
                expr.span,
                "message on why the lint is emitted",
                |diag| {
                    // v Build and emit the suggestion
                    let mut app = Applicability::MachineApplicable;
                    let expr_snippet = snippet_with_applicability(cx, expr.span, "_", &mut app);
                    let sugg = format!("foo + {expr_snippet} * bar");
                    diag.span_suggestion(expr.span, "use", sugg, app);
                }
            );
        }
    }
}
```

Suggestions generally use the [`format!`](../../../alloc/format-macro.md) macro to interpolate the
old values with the new ones. For information on getting code snippets, see [Snippets](snippets.md).

Source: [`emitting_lints`](https://doc.rust-lang.org/1.100.1/clippy/development/emitting_lints.html#suggestions-automatic-fixes).
