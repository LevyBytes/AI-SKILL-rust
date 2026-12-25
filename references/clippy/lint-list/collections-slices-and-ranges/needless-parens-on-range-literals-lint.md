# `clippy::needless_parens_on_range_literals` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.63.0.

Message: needless parenthesis on range literals can be removed

## What it does

The lint checks for parenthesis on literals in range statements that are
superfluous.

## Why is this bad?

Having superfluous parenthesis makes the code less readable
overhead when reading.

## Example

```rust,no_run
for i in (0)..10 {
  println!("{i}");
}
```

Use instead:

```rust,no_run
for i in 0..10 {
  println!("{i}");
}
```

Source: [`needless_parens_on_range_literals.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/needless_parens_on_range_literals.rs#L10).
