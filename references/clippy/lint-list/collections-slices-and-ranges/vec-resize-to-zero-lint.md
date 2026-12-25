# `clippy::vec_resize_to_zero` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: 1.46.0.

Message: emptying a vector with `resize(0, an_int)` instead of `clear()` is probably an argument inversion mistake

## What it does

Finds occurrences of `Vec::resize(0, an_int)`

## Why is this bad?

This is probably an argument inversion mistake.

## Example

```rust,no_run
vec![1, 2, 3, 4, 5].resize(0, 5)
```

Use instead:

```rust,no_run
vec![1, 2, 3, 4, 5].clear()
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L4854).
