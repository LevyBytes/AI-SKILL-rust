# `clippy::mismatched_bit_width_type` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.98.0.

Message: type mismatch in bit width calculation

## What it does

Checks for usage of `T::BITS - x.leading_zeros()` where T and x are of different types.

## Why is this bad?

Substracting `leading_zeros` from the number of bits of another type might be
a buggy implementation of the `bit_width` method.

## Example

```rust,no_run
let x: u64 = 5;
let bit_width = u32::BITS - x.leading_zeros();
```

Use instead:

```rust,no_run
let x: u64 = 5;
let bit_width = x.bit_width();
```

Source: [`bit_width.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/bit_width.rs#L34).
