# `clippy::possible_missing_comma` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: pre 1.29.0.

Message: possible missing comma in array

## What it does

Checks for possible missing comma in an array. It lints if
an array element is a binary operator expression and it lies on two lines.

## Why is this bad?

This could lead to unexpected results.

## Example

```rust,ignore
let a = &[
    -1, -2, -3 // <= no comma here
    -4, -5, -6
];
```

Source: [`formatting.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/formatting.rs#L8).
