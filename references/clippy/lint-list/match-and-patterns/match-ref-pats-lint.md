# `clippy::match_ref_pats` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: a `match` or `if let` with all arms prefixed with `&` instead of deref-ing the match expression

## What it does

Checks for matches where all arms match a reference,
suggesting to remove the reference and deref the matched expression
instead. It also checks for `if let &foo = bar` blocks.

## Why is this bad?

It just makes the code less readable. That reference
destructuring adds nothing to the code.

## Example

```rust,ignore
match x {
    &A(ref y) => foo(y),
    &B => bar(),
    _ => frob(&x),
}
```

Use instead:

```rust,ignore
match *x {
    A(ref y) => foo(y),
    B => bar(),
    _ => frob(x),
}
```

Source: [`matches/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/matches/mod.rs#L389).
