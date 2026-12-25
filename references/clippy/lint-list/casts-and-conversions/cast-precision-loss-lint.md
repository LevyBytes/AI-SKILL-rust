# `clippy::cast_precision_loss` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: casts that cause loss of precision, e.g., `x as f32` where `x: u64`

## What it does

Checks for casts from any numeric type to a float type where
the receiving type cannot store all values from the original type without
rounding errors. This possible rounding is to be expected, so this lint is
`Allow` by default.

Basically, this warns on casting any integer with 32 or more bits to `f32`
or any 64-bit integer to `f64`.

## Why is this bad?

It's not bad at all. But in some applications it can be
helpful to know where precision loss can take place. This lint can help find
those places in the code.

## Example

```rust,no_run
let x = u64::MAX;
x as f64;
```

Source: [`casts/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/casts/mod.rs#L340).
