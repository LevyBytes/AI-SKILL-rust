# `clippy::neg_multiply` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: multiplying integers by `-1`

## What it does

Checks for multiplication by -1 as a form of negation.

## Why is this bad?

It's more readable to just negate.

## Example

```rust,ignore
let a = x * -1;
```

Use instead:

```rust,ignore
let a = -x;
```

Source: [`neg_multiply.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/neg_multiply.rs#L11).
