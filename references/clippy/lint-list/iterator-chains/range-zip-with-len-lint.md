# `clippy::range_zip_with_len` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: zipping iterator with a range when `enumerate()` would do

## What it does

Checks for zipping a collection with the range of
`0.._.len()`.

## Why is this bad?

The code is better expressed with `.enumerate()`.

## Example

```rust,no_run
# let x = vec![1];
let _ = x.iter().zip(0..x.len());
```

Use instead:

```rust,no_run
# let x = vec![1];
let _ = x.iter().enumerate();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L3222).
