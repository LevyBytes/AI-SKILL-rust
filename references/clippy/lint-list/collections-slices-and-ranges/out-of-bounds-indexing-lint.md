# `clippy::out_of_bounds_indexing` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: pre 1.29.0.

Message: out of bounds constant indexing

## What it does

Checks for out of bounds array indexing with a constant
index.

## Why is this bad?

This will always panic at runtime.

## Example

```rust,no_run
let x = [1, 2, 3, 4];

x[9];
&x[2..9];
```

Use instead:

```rust,no_run
# let x = [1, 2, 3, 4];
// Index within bounds

x[0];
x[3];
```

Source: [`indexing_slicing.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/indexing_slicing.rs#L65).
