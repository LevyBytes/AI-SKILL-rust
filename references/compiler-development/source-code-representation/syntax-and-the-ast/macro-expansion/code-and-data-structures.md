# Macro expansion: where the code lives and its data structures

Rust has a very powerful macro system.
In the previous chapter, we saw how
the parser sets aside macros to be expanded (using temporary [placeholders](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_expand/placeholders/index.html)).
This chapter is about the process of expanding those macros iteratively until
we have a complete [*Abstract Syntax Tree* (AST)](../ast-validation.md) for our crate with no
unexpanded macros (or a compile error).

First, we discuss the algorithm that expands and integrates macro output into ASTs.
Next, we take a look at how hygiene data is collected.
Finally, we look at the specifics of expanding different types of macros.

Many of the algorithms and data structures described below are in [`rustc_expand`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_expand/index.html),
with fundamental data structures in [`rustc_expand::base`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_expand/base/index.html).

Also of note, `cfg` and `cfg_attr` are treated specially from other macros, and are
handled in [`rustc_expand::config`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_expand/config/index.html).

## Other Data Structures

Here are some other notable data structures involved in expansion and integration:

- [`ResolverExpand`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_expand/base/trait.ResolverExpand.html) - a `trait` used to break crate dependencies.
  This allows the resolver services to be used in [`rustc_ast`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_ast/index.html), despite [`rustc_resolve`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_resolve/index.html) and
  pretty much everything else depending on [`rustc_ast`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_ast/index.html).
- [`ExtCtxt`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_expand/base/struct.ExtCtxt.html)/[`ExpansionData`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_expand/base/struct.ExpansionData.html) - holds various intermediate expansion infrastructure data.
- [`Annotatable`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_expand/base/enum.Annotatable.html) - a piece of AST that can be an attribute target, almost the same
  thing as [`AstFragment`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_expand/expand/enum.AstFragment.html) except for types and patterns that can be produced by
  macros but cannot be annotated with attributes.
- [`MacResult`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_expand/base/trait.MacResult.html) - a "polymorphic" AST fragment, something that can turn into
  a different [`AstFragment`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_expand/expand/enum.AstFragment.html) depending on its [`AstFragmentKind`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_expand/expand/enum.AstFragmentKind.html) (i.e. an item,
  expression, pattern, etc).

Source: [`macro-expansion`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/macro-expansion.md).
