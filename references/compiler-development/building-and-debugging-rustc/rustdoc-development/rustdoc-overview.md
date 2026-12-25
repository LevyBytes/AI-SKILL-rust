# Rustdoc overview: from compiler internals to pages

`rustdoc` lives in-tree with the compiler and standard library.
This chapter is about how it works.
For information about Rustdoc's features and how to use them, see
the [Rustdoc book](../../../rustdoc/what-is-rustdoc/first-run-on-a-crate.md).
For more details about how rustdoc works, see the ["Rustdoc internals" chapter](../../high-level-compiler-architecture/rustdoc-internals/from-crate-to-clean.md).

`rustdoc` uses `rustc` internals (and, of course, the standard library), so you
will have to build the compiler and `std` once before you can build `rustdoc`.

Rustdoc is implemented entirely within the crate [`librustdoc`](https://github.com/rust-lang/rust/tree/HEAD/src/librustdoc).
It runs the compiler up to the point where we have an internal representation of a
crate (HIR) and the ability to run some queries about the types of items.
[HIR](../../source-code-representation/the-hir-high-level-ir/the-hir-and-the-crate-type.md) and [queries](../../high-level-compiler-architecture/queries-demand-driven-compilation/invoking-and-executing-queries.md) are discussed in the linked chapters.

`librustdoc` performs two major steps after that to render a set of documentation:

* "Clean" the AST into a form that's more suited to creating documentation (and
  slightly more resistant to churn in the compiler).
* Use this cleaned AST to render a crate's documentation, one page at a time.

Naturally, there's more than just this, and those descriptions simplify out
lots of details, but that's the high-level overview.

(Side note: `librustdoc` is a library crate!
The `rustdoc` binary is created using the project in [`src/tools/rustdoc`](https://github.com/rust-lang/rust/tree/HEAD/src/tools/rustdoc).
Note that literally all that does is call the `main()` that's in this crate's `lib.rs`, though.)

Source: [`rustdoc`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/rustdoc.md).
