# Float types: conversion traits of `f64` and `f128`

Written out for `f64`; `f128` reads its own name there. A line that names types limits what follows to them.

## Conversion traits

For `f64`:

```rust
impl FromStr for f64
impl FloatToInt<u8> for f64
impl FloatToInt<u16> for f64
impl FloatToInt<u32> for f64
impl FloatToInt<u64> for f64
impl FloatToInt<u128> for f64
impl FloatToInt<usize> for f64
impl FloatToInt<i8> for f64
impl FloatToInt<i16> for f64
impl FloatToInt<i32> for f64
impl FloatToInt<i64> for f64
impl FloatToInt<i128> for f64
impl FloatToInt<isize> for f64
impl FloatToFloat<f64> for f16
impl FloatToFloat<f64> for f32
impl FloatToFloat<f16> for f64
impl FloatToFloat<f32> for f64
impl FloatToFloat<f64> for f64
impl FloatToFloat<f128> for f64
impl FloatToFloat<f64> for f128
impl From<i8> for f64
impl From<i16> for f64
impl From<i32> for f64
impl From<u8> for f64
impl From<u16> for f64
impl From<u32> for f64
impl From<f16> for f64
impl From<f32> for f64
impl From<f64> for f128
impl From<bool> for f64
```

For `f128`:

```rust
impl FloatToInt<u8> for f128
impl FloatToInt<u16> for f128
impl FloatToInt<u32> for f128
impl FloatToInt<u64> for f128
impl FloatToInt<u128> for f128
impl FloatToInt<usize> for f128
impl FloatToInt<i8> for f128
impl FloatToInt<i16> for f128
impl FloatToInt<i32> for f128
impl FloatToInt<i64> for f128
impl FloatToInt<i128> for f128
impl FloatToInt<isize> for f128
impl FloatToFloat<f128> for f16
impl FloatToFloat<f128> for f32
impl FloatToFloat<f128> for f64
impl FloatToFloat<f16> for f128
impl FloatToFloat<f32> for f128
impl FloatToFloat<f64> for f128
impl FloatToFloat<f128> for f128
impl From<i8> for f128
impl From<i16> for f128
impl From<i32> for f128
impl From<i64> for f128
impl From<u8> for f128
impl From<u16> for f128
impl From<u32> for f128
impl From<u64> for f128
impl From<f16> for f128
impl From<f32> for f128
impl From<f64> for f128
impl From<bool> for f128
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1368).
