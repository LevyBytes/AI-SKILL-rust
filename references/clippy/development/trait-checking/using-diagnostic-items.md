# Checking a trait through its diagnostic item

## Trait Checking

Besides [type checking](../type-checking/getting-the-type-of-an-expression.md), we might want to examine if
a specific type `Ty` implements certain trait when implementing a lint.
There are three approaches to achieve this, depending on if the target trait
that we want to examine has a [diagnostic item](../../../compiler-development/supporting-infrastructure/errors-and-lints/diagnostic-items/what-they-are-and-finding-them.md),
[lang item](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/lang_items/struct.LanguageItems.html), or neither.

## Using Diagnostic Items

As explained in the [Rust Compiler Development Guide](../../../compiler-development/getting-started/where-to-start.md), diagnostic items
are introduced for identifying types via [Symbols](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/symbol/struct.Symbol.html).

For instance, if we want to examine whether an expression implements
the `Iterator` trait, we could simply write the following code,
providing the `LateContext` (`cx`), our expression at hand, and
the symbol of the trait in question:

```rust
use clippy_utils::sym;
use clippy_utils::ty::implements_trait;
use rustc_hir::Expr;
use rustc_lint::{LateContext, LateLintPass};

impl LateLintPass<'_> for CheckIteratorTraitLint {
    fn check_expr(&mut self, cx: &LateContext<'_>, expr: &Expr<'_>) {
        let implements_iterator = (cx.tcx.get_diagnostic_item(sym::Iterator))
            .is_some_and(|id| implements_trait(cx, cx.typeck_results().expr_ty(expr), id, &[]));
        if implements_iterator {
            // [...]
        }

    }
}
```

> **Note**: Refer to [this index](https://doc.rust-lang.org/beta/nightly-rustc/rustc_span/symbol/sym/index.html) for all the defined `Symbol`s.

Source: [`trait_checking`](https://doc.rust-lang.org/1.100.1/clippy/development/trait_checking.html).
