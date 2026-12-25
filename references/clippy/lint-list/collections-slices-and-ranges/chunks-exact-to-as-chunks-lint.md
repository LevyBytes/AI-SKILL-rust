# `clippy::chunks_exact_to_as_chunks` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.98.0.

Message: using `chunks_exact` with constant when `as_chunks` is more ergonomic

## What it does

Checks for usage of `chunks_exact` or `chunks_exact_mut` with a constant chunk size.

## Why is this bad?

`as_chunks` provides better ergonomics and type safety by returning arrays instead of slices.
It was stabilized in Rust 1.88.

## Example

```rust,no_run
let slice = [1, 2, 3, 4, 5, 6];
let mut it = slice.chunks_exact(2);
for chunk in it {}
```

Use instead:

```rust,no_run
let slice = [1, 2, 3, 4, 5, 6];
let (chunks, remainder) = slice.as_chunks::<2>();
for chunk in chunks {}
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L371).
