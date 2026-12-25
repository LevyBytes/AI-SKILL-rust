# `clippy::maybe_infinite_iter` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: possible infinite iteration

## What it does

Checks for iteration that may be infinite.

## Why is this bad?

While there may be places where this is acceptable
(e.g., in event streams), in most cases this is simply an error.

## Known problems

The code may have a condition to stop iteration, but
this lint is not clever enough to analyze it.

## Example

```rust,no_run
let infinite_iter = 0..;
[0..].iter().zip(infinite_iter.take_while(|x| *x > 5));
```

Source: [`infinite_iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/infinite_iter.rs#L29).
