# Future work: more Rust syntax and other languages

## Future possibilities: Implement rest of Rust Syntax

The current project only implements a small part of the Rust syntax. In the
future, this should incrementally be extended to more syntax to allow
implementing more lints. Implementing more of the Rust syntax requires extending
the `PatternTree` and `IsMatch` implementations, but should be relatively
straight-forward.

## Supporting other syntaxes

Most of the proposed system is language-agnostic. For example, the pattern
syntax could also be used to describe patterns for other programming languages.

In order to support other languages' syntaxes, one would need to implement
another `PatternTree` that sufficiently describes the languages' AST and
implement `IsMatch` for this `PatternTree` and the languages' AST.

One aspect of this is that it would even be possible to write lints that work on
the pattern syntax itself. For example, when writing the following pattern

```rust
pattern!{
    my_pattern: Expr =
        Array( Lit(Bool(false)) Lit(Bool(false)) )
}
```

a lint that works on the pattern syntax's AST could suggest using this pattern
instead:

```rust
pattern!{
    my_pattern: Expr =
        Array( Lit(Bool(false)){2} )
}
```

In the future, Clippy could use this system to also provide lints for custom
syntaxes like those found in macros.

Source: [`syntax-tree-patterns`](https://doc.rust-lang.org/1.100.1/clippy/development/proposals/syntax-tree-patterns.html#implement-rest-of-rust-syntax).
