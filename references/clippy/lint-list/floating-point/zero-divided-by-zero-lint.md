# `clippy::zero_divided_by_zero` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: usage of `0.0 / 0.0` to obtain NaN instead of `f32::NAN` or `f64::NAN`

## What it does

Checks for `0.0 / 0.0`.

## Why is this bad?

It's less readable than `f32::NAN` or `f64::NAN`.

## Example

```rust,no_run
let nan = 0.0f32 / 0.0;
```

Use instead:

```rust,no_run
let nan = f32::NAN;
```

Source: [`zero_div_zero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/zero_div_zero.rs#L6).
