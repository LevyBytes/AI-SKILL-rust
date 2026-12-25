# Checking a trait through its path in `clippy_utils::paths`

## Using Type Path

If neither diagnostic item nor a language item is available, we can use
[`clippy_utils::paths`](https://github.com/rust-lang/rust-clippy/blob/master/clippy_utils/src/paths.rs) to determine get a trait's `DefId`.

> **Note**: This approach should be avoided if possible, the best thing to do would be to make a PR to [`rust-lang/rust`](https://github.com/rust-lang/rust) adding a diagnostic item.

Below, we check if the given `expr` implements [`core::iter::Step`](../../../core/iter/step-trait/step-trait.md):

```rust
use clippy_utils::paths;
use clippy_utils::ty::implements_trait;
use rustc_hir::Expr;
use rustc_lint::{LateContext, LateLintPass};

impl LateLintPass<'_> for CheckIterStep {
    fn check_expr(&mut self, cx: &LateContext<'_>, expr: &Expr<'_>) {
        let ty = cx.typeck_results().expr_ty(expr);
        if let Some(trait_def_id) = paths::ITER_STEP.first(cx)
            && implements_trait(cx, ty, trait_def_id, &[])
        {
            println!("`expr` implements the `core::iter::Step` trait!");
        }
    }
}
```

Source: [`trait_checking`](https://doc.rust-lang.org/1.100.1/clippy/development/trait_checking.html#using-type-path).
