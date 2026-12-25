# `clippy::lossy_float_literal` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.43.0.

Message: lossy whole number float literals

## What it does

Checks for whole number float literals that
cannot be represented as the underlying type without loss.

## Why restrict this?

If the value was intended to be exact, it will not be.
This may be especially surprising when the lost precision is to the left of the decimal point.

## Example

```rust,no_run
let _: f32 = 16_777_217.0; // 16_777_216.0
```

Use instead:

```rust,no_run
let _: f32 = 16_777_216.0;
let _: f64 = 16_777_217.0;
```

Source: [`float_literal.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/float_literal.rs#L38).
