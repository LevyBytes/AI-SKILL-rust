# `clippy::reserve_after_initialization` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.74.0.

Message: `reserve` called immediately after `Vec` creation

## What it does

Informs the user about a more concise way to create a vector with a known capacity.

## Why is this bad?

The `Vec::with_capacity` constructor is less complex.

## Example

```rust,no_run
let mut v: Vec<usize> = vec![];
v.reserve(10);
```

Use instead:

```rust,no_run
let mut v: Vec<usize> = Vec::with_capacity(10);
```

Source: [`reserve_after_initialization.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/reserve_after_initialization.rs#L12).
