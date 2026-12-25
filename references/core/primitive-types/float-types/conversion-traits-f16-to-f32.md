# Float types: conversion traits of `f16` and `f32`

Written out for `f32`; `f16` reads its own name there. A line that names types limits what follows to them.

## Conversion traits

For `f16`:

```rust
impl FromStr for f16
impl FloatToInt<u8> for f16
impl FloatToInt<u16> for f16
impl FloatToInt<u32> for f16
impl FloatToInt<u64> for f16
impl FloatToInt<u128> for f16
impl FloatToInt<usize> for f16
impl FloatToInt<i8> for f16
impl FloatToInt<i16> for f16
impl FloatToInt<i32> for f16
impl FloatToInt<i64> for f16
impl FloatToInt<i128> for f16
impl FloatToInt<isize> for f16
impl FloatToFloat<f16> for f16
impl FloatToFloat<f32> for f16
impl FloatToFloat<f64> for f16
impl FloatToFloat<f128> for f16
impl FloatToFloat<f16> for f32
impl FloatToFloat<f16> for f64
impl FloatToFloat<f16> for f128
impl From<i8> for f16
impl From<u8> for f16
impl From<f16> for f32
impl From<f16> for f64
impl From<f16> for f128
impl From<bool> for f16
```

For `f32`:

```rust
impl From<f16b> for f32
impl FromStr for f32
impl FloatToInt<u8> for f32
impl FloatToInt<u16> for f32
impl FloatToInt<u32> for f32
impl FloatToInt<u64> for f32
impl FloatToInt<u128> for f32
impl FloatToInt<usize> for f32
impl FloatToInt<i8> for f32
impl FloatToInt<i16> for f32
impl FloatToInt<i32> for f32
impl FloatToInt<i64> for f32
impl FloatToInt<i128> for f32
impl FloatToInt<isize> for f32
impl FloatToFloat<f32> for f16
impl FloatToFloat<f16> for f32
impl FloatToFloat<f32> for f32
impl FloatToFloat<f64> for f32
impl FloatToFloat<f128> for f32
impl FloatToFloat<f32> for f64
impl FloatToFloat<f32> for f128
impl From<i8> for f32
impl From<i16> for f32
impl From<u8> for f32
impl From<u16> for f32
impl From<f16> for f32
impl From<f32> for f64
impl From<f32> for f128
impl From<bool> for f32
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1141).
