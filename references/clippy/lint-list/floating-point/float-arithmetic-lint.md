# `clippy::float_arithmetic` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: pre 1.29.0.

Message: any floating-point arithmetic statement

## What it does

Checks for float arithmetic.

## Why restrict this?

For some embedded systems or kernel development, it
can be useful to rule out floating-point numbers.

## Example

```rust,no_run
# let a = 0.0;
a + 1.0;
```

Source: [`operators/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/operators/mod.rs#L342).
