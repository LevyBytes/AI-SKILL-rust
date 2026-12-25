# Getting an expression's type: `LateContext` and `TypeckResults`

## Type Checking

When we work on a new lint or improve an existing lint, we might want
to retrieve the type `Ty` of an expression `Expr` for a variety of
reasons. This can be achieved by utilizing the [`LateContext`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint/struct.LateContext.html)
that is available for [`LateLintPass`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint/trait.LateLintPass.html).

## `LateContext` and `TypeckResults`

The lint context [`LateContext`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint/struct.LateContext.html) and [`TypeckResults`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/struct.TypeckResults.html)
(returned by `LateContext::typeck_results`) are the two most useful data structures
in `LateLintPass`. They allow us to jump to type definitions and other compilation
stages such as HIR.

> Note: `LateContext.typeck_results`'s return value is [`TypeckResults`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/struct.TypeckResults.html)
> and is created in the type checking step, it includes useful information such as types of
> expressions, ways to resolve methods and so on.

`TypeckResults` contains useful methods such as [`expr_ty`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/struct.TypeckResults.html#method.expr_ty),
which gives us access to the underlying structure [`Ty`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/struct.Ty.html) of a given expression.

```rust
pub fn expr_ty(&self, expr: &Expr<'_>) -> Ty<'tcx>
```

As a side note, besides `expr_ty`, [`TypeckResults`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/struct.TypeckResults.html) contains a
[`pat_ty()`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/typeck_results/struct.TypeckResults.html#method.pat_ty) method that is useful for retrieving a type from a pattern.

## Useful Links

Below are some useful links to further explore the concepts covered
in this chapter:

- [Stages of compilation](../../../compiler-development/high-level-compiler-architecture/layout-of-the-rust-repository.md)
- [Diagnostic items](../../../compiler-development/supporting-infrastructure/errors-and-lints/diagnostic-items/what-they-are-and-finding-them.md)
- [Type checking](../../../compiler-development/analysis/hir-type-checking/type-collection-and-body-checking.md)
- [Ty module](../../../compiler-development/analysis/the-ty-module-representing-types/ty-vs-hir-ty.md)

Source: [`type_checking`](https://doc.rust-lang.org/1.100.1/clippy/development/type_checking.html).
