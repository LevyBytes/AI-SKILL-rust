# `clippy::erasing_op` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: pre 1.29.0.

Message: using erasing operations, e.g., `x * 0` or `y & 0`

## What it does

Checks for erasing operations, e.g., `x * 0`.

## Why is this bad?

The whole expression can be replaced by zero.
This is most likely not the intended outcome and should probably be
corrected

## Example

```rust,no_run
let x = 1;
0 / x;
0 * x;
x & 0;
```

Source: [`operators/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/operators/mod.rs#L320).
