# `clippy::manual_bit_width` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.98.0.

Message: manually reimplementing `bit_width`

## What it does

Checks for usage of `T::BITS - x.leading_zeros()` when `x.bit_width()` is available.

## Why is this bad?

 Manual reimplementations of `bit_width` increase code complexity for little benefit.

## Example

```rust,no_run
let x: u32 = 5;
let bit_width = u32::BITS - x.leading_zeros();
```

Use instead:

```rust,no_run
let x: u32 = 5;
let bit_width = x.bit_width();
```

Source: [`bit_width.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/bit_width.rs#L11).
