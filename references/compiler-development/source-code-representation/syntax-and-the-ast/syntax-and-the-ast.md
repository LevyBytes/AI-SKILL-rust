# Syntax and the AST: the steps before HIR

Working directly with source code is very inconvenient and error-prone.
Thus, before we do anything else, we convert raw source code into an
[Abstract Syntax Tree (AST)](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_parse/index.html).
It turns out that doing this involves a lot of work,
including [lexing, parsing](lexing-and-parsing.md), [macro expansion](macro-expansion/code-and-data-structures.md), [name resolution](name-resolution/basics.md), conditional
compilation, [feature-gate checking](feature-gate-definitions.md), and [validation](ast-validation.md) of the [AST](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_parse/index.html).
In this chapter, we take a look at all of these steps.

Notably, there isn't always a clean ordering between these tasks.
For example, macro expansion relies on name resolution to resolve the names of macros and imports.
And parsing requires macro expansion, which in turn may require parsing the output of the macro.

Source: [`syntax-intro`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/syntax-intro.md).
