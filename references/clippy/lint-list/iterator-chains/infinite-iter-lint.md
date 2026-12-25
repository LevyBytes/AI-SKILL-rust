# `clippy::infinite_iter` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: pre 1.29.0.

Message: infinite iteration

## What it does

Checks for iteration that is guaranteed to be infinite.

## Why is this bad?

While there may be places where this is acceptable
(e.g., in event streams), in most cases this is simply an error.

## Example

```rust,no_run
use std::iter;

iter::repeat(1_u8).collect::<Vec<_>>();
```

Source: [`infinite_iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/infinite_iter.rs#L9).
