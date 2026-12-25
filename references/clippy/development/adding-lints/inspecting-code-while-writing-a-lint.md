# Seeing what a lint sees: `#[clippy::author]`, `#[clippy::dump]` and `dbg!`

## Author lint

If you have trouble implementing your lint, there is also the internal `author`
lint to generate Clippy code that detects the offending pattern. It does not
work for all the Rust syntax, but can give a good starting point.

The quickest way to use it, is the [Rust playground:
play.rust-lang.org](https://play.rust-lang.org/?version=nightly&mode=debug&edition=2024&gist=9a12cb60e5c6ad4e3003ac6d5e63cf55). Put the code you want to lint into the
editor and add the `#[clippy::author]` attribute above the item. Then run Clippy
via `Tools -> Clippy` and you should see the generated code in the output below.

[Here](https://play.rust-lang.org/?version=nightly&mode=debug&edition=2024&gist=9a12cb60e5c6ad4e3003ac6d5e63cf55) is an example on the playground.

If the command was executed successfully, you can copy the code over to where
you are implementing your lint.

## Print HIR lint

To implement a lint, it's helpful to first understand the internal
representation that rustc uses. Clippy has the `#[clippy::dump]` attribute that
prints the [_High-Level Intermediate Representation (HIR)_](../../../compiler-development/source-code-representation/the-hir-high-level-ir/the-hir-and-the-crate-type.md) of the item,
statement, or expression that the attribute is attached to. To attach the
attribute to expressions you often need to enable
`#![feature(stmt_expr_attributes)]`.

[Here](https://play.rust-lang.org/?version=nightly&mode=debug&edition=2024&gist=daf14db3a7f39ca467cd1b86c34b9afb) you can find an example, just select _Tools_ and run
_Clippy_.

## Debugging

If you want to debug parts of your lint implementation, you can use the [`dbg!`](../../../std/macros/dbg-macro.md)
macro anywhere in your code. Running the tests should then include the debug
output in the `stdout` part.

Source: [`adding_lints`](https://doc.rust-lang.org/1.100.1/clippy/development/adding_lints.html#author-lint).
