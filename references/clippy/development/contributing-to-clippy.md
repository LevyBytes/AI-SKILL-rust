# Contributing to Clippy: where to start

## Clippy Development

Hello fellow Rustacean! If you made it here, you're probably interested in
making Clippy better by contributing to it. In that case, welcome to the
project!

> _Note:_ If you're just interested in using Clippy, there's nothing to see from
> this point onward, and you should return to one of the earlier chapters.

### Getting started

If this is your first time contributing to Clippy, you should first read the
[Basics docs](basics/get-the-code.md). This will explain the basics on how to get the source
code and how to compile and test the code.

### Additional Readings for Beginners

If a dear reader of this documentation has never taken a class on compilers
and interpreters, it might be confusing as to why AST level deals with only
the language's syntax. And some readers might not even understand what lexing,
parsing, and AST mean.

This documentation serves by no means as a crash course on compilers or language design.
And for details specifically related to Rust, the [Rustc Development Guide](../../compiler-development/getting-started/where-to-start.md)
is a far better choice to peruse.

The [Syntax and AST](../../compiler-development/source-code-representation/syntax-and-the-ast/syntax-and-the-ast.md) chapter and the [High-Level IR](../../compiler-development/source-code-representation/the-hir-high-level-ir/the-hir-and-the-crate-type.md) chapter are
great introduction to the concepts mentioned in this chapter.

Some readers might also find the [introductory chapter](https://craftinginterpreters.com/a-map-of-the-territory.html) of
Robert Nystrom's _Crafting Interpreters_ a helpful overview of compiled and
interpreted languages before jumping back to the Rustc guide.

### Writing code

If you have done the basic setup, it's time to start hacking.

The [Adding lints](adding-lints/steps-for-a-new-lint.md) chapter is a walk through on how to add a
new lint to Clippy. This is also interesting if you just want to fix a lint,
because it also covers how to test lints and gives an overview of the bigger
picture.

If you want to add a new lint or change existing ones apart from bugfixing, it's
also a good idea to give the [stability guarantees](https://github.com/rust-lang/rfcs/blob/master/text/2476-clippy-uno.md#stability-guarantees) and
[lint categories](https://github.com/rust-lang/rfcs/blob/master/text/2476-clippy-uno.md#lint-audit-and-categories) sections of the [Clippy 1.0 RFC](https://github.com/rust-lang/rfcs/blob/master/text/2476-clippy-uno.md) a
quick read. The lint categories are also described [earlier in this
book](../lint-groups-on-by-default.md).

> _Note:_ Some higher level things about contributing to Clippy are still
> covered in the [`CONTRIBUTING.md`](https://github.com/rust-lang/rust-clippy/blob/master/CONTRIBUTING.md) document. Some of those will be moved to
> the book over time, like:
> - Finding something to fix
> - IDE setup
> - High level overview on how Clippy works
> - Triage procedure

Source: [`development`](https://doc.rust-lang.org/1.100.1/clippy/development/index.html).
