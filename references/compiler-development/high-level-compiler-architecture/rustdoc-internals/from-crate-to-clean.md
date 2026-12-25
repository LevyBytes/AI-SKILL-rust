# Rustdoc internals: from crate to clean

## Rustdoc internals

This page describes [`rustdoc`](https://github.com/rust-lang/rust/tree/HEAD/src/tools/rustdoc)'s passes and modes.
For an overview of `rustdoc`, see the ["Rustdoc overview" chapter](../../building-and-debugging-rustc/rustdoc-development/rustdoc-overview.md).

## From crate to clean

In [`core.rs`](https://github.com/rust-lang/rust/blob/HEAD/src/librustdoc/core.rs) are two central items: the [`rustdoc::core::DocContext`](https://doc.rust-lang.org/nightly/nightly-rustc/rustdoc/core/struct.DocContext.html)
`struct`, and the [`rustdoc::core::run_global_ctxt`](https://doc.rust-lang.org/nightly/nightly-rustc/rustdoc/core/fn.run_global_ctxt.html) function.
The latter is where `rustdoc` calls out to `rustc` to compile a crate to the point where
`rustdoc` can take over.
The former is a state container used when crawling through a crate to gather its documentation.

The main process of crate crawling is done in [`clean/mod.rs`](https://github.com/rust-lang/rust/blob/HEAD/src/librustdoc/clean/mod.rs) through several
functions with names that start with `clean_`.
Each function accepts an `hir`
or `ty` data structure, and outputs a `clean` structure used by `rustdoc`.
For example, [this function for converting lifetimes](https://doc.rust-lang.org/nightly/nightly-rustc/src/rustdoc/clean/mod.rs.html#256-267):

```rust,ignore
fn clean_lifetime<'tcx>(lifetime: &hir::Lifetime, cx: &mut DocContext<'tcx>) -> Lifetime {
    if let Some(
        rbv::ResolvedArg::EarlyBound(did)
        | rbv::ResolvedArg::LateBound(_, _, did)
        | rbv::ResolvedArg::Free(_, did),
    ) = cx.tcx.named_bound_var(lifetime.hir_id)
        && let Some(lt) = cx.args.get(&did).and_then(|arg| arg.as_lt())
    {
        return lt.clone();
    }
    Lifetime(lifetime.ident.name)
}
```

Also, `clean/mod.rs` defines the types for the "cleaned" [Abstract Syntax Tree
(`AST`)](../../source-code-representation/syntax-and-the-ast/ast-validation.md) used later to render documentation pages.
Each usually accompanies a
`clean_*` function that takes some [`AST`](../../source-code-representation/syntax-and-the-ast/ast-validation.md) or [High-Level Intermediate
Representation (`HIR`)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir/index.html) type from `rustc` and converts it into the appropriate "cleaned" type.
"Big" items like modules or associated items may
have some extra processing in its `clean` function, but for the most part these
`impl`s are straightforward conversions.
The "entry point" to this module is
[`clean::utils::krate`](https://doc.rust-lang.org/nightly/nightly-rustc/rustdoc/clean/utils/fn.krate.html#), which is called by [`run_global_ctxt`](https://doc.rust-lang.org/nightly/nightly-rustc/rustdoc/core/fn.run_global_ctxt.html).

The first step in [`clean::utils::krate`](https://doc.rust-lang.org/nightly/nightly-rustc/src/rustdoc/clean/utils.rs.html#31-77) is to invoke
[`visit_ast::RustdocVisitor`](https://doc.rust-lang.org/nightly/nightly-rustc/rustdoc/visit_ast/struct.RustdocVisitor.html) to process the module tree into an intermediate [`visit_ast::Module`](https://doc.rust-lang.org/nightly/nightly-rustc/rustdoc/visit_ast/struct.Module.html).
This is the step that actually crawls the
[`rustc_middle::hir::Crate`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/hir/struct.Crate.html), normalizing various aspects of name resolution, such as:

  * handling `#[doc(inline)]` and `#[doc(no_inline)]`
  * handling import globs and cycles, so there are no duplicates or infinite
    directory trees
  * inlining public `use` exports of private items, or showing a "Reexport"
    line in the module page
  * inlining items with `#[doc(hidden)]` if the base item is hidden but the
  * showing `#[macro_export]`-ed macros at the crate root, regardless of whether
    they're defined as a reexport or not

After this step, `clean::krate` invokes [`clean_doc_module`](https://doc.rust-lang.org/nightly/nightly-rustc/rustdoc/clean/fn.clean_doc_module.html), which actually
converts the `HIR` items to the cleaned [`AST`](../../source-code-representation/syntax-and-the-ast/ast-validation.md).
This is also the step where cross-crate inlining is performed,
which requires converting `rustc_middle` data structures into the cleaned [`AST`](../../source-code-representation/syntax-and-the-ast/ast-validation.md).

The other major thing that happens in `clean/mod.rs` is the collection of doc
comments and `#[doc=""]` attributes into a separate field of the [`Attributes`](https://doc.rust-lang.org/nightly/nightly-rustc/rustdoc/clean/types/struct.Attributes.html)
`struct`, present on anything that gets hand-written documentation.
This makes it easier to collect this documentation later in the process.

The primary output of this process is a [`clean::types::Crate`](https://doc.rust-lang.org/nightly/nightly-rustc/rustdoc/clean/types/struct.Crate.html) with a tree of [`Item`](https://doc.rust-lang.org/nightly/nightly-rustc/rustdoc/clean/types/struct.Item.html)s
which describe the publicly-documentable items in the target crate.

## See also

- The [`rustdoc` api docs](https://doc.rust-lang.org/nightly/nightly-rustc/rustdoc/)
- [An overview of `rustdoc`](../../building-and-debugging-rustc/rustdoc-development/rustdoc-overview.md)
- [The rustdoc user guide](../../../rustdoc/what-is-rustdoc/first-run-on-a-crate.md)

Source: [`rustdoc-internals`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/rustdoc-internals.md).
