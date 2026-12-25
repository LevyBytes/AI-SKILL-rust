# Shifting other integers by a `usize` with `Shl` and `ShlAssign`

## Integer types

```rust
impl Shl<usize> for u8
impl Shl<usize> for &u8
impl Shl<&usize> for u8
impl Shl<&usize> for &u8
impl Shl<usize> for u16
impl Shl<usize> for &u16
impl Shl<&usize> for u16
impl Shl<&usize> for &u16
impl Shl<usize> for u32
impl Shl<usize> for &u32
impl Shl<&usize> for u32
impl Shl<&usize> for &u32
impl Shl<usize> for u64
impl Shl<usize> for &u64
impl Shl<&usize> for u64
impl Shl<&usize> for &u64
impl Shl<usize> for u128
impl Shl<usize> for &u128
impl Shl<&usize> for u128
impl Shl<&usize> for &u128
impl Shl<usize> for i8
impl Shl<usize> for &i8
impl Shl<&usize> for i8
impl Shl<&usize> for &i8
impl Shl<usize> for i16
impl Shl<usize> for &i16
impl Shl<&usize> for i16
impl Shl<&usize> for &i16
impl Shl<usize> for i32
impl Shl<usize> for &i32
impl Shl<&usize> for i32
impl Shl<&usize> for &i32
impl Shl<usize> for i64
impl Shl<usize> for &i64
impl Shl<&usize> for i64
impl Shl<&usize> for &i64
impl Shl<usize> for i128
impl Shl<usize> for &i128
impl Shl<&usize> for i128
impl Shl<&usize> for &i128
impl Shl<usize> for isize
impl Shl<usize> for &isize
impl Shl<&usize> for isize
impl Shl<&usize> for &isize
impl ShlAssign<usize> for u8
impl ShlAssign<&usize> for u8
impl ShlAssign<usize> for u16
impl ShlAssign<&usize> for u16
impl ShlAssign<usize> for u32
impl ShlAssign<&usize> for u32
impl ShlAssign<usize> for u64
impl ShlAssign<&usize> for u64
impl ShlAssign<usize> for u128
impl ShlAssign<&usize> for u128
impl ShlAssign<usize> for i8
impl ShlAssign<&usize> for i8
impl ShlAssign<usize> for i16
impl ShlAssign<&usize> for i16
impl ShlAssign<usize> for i32
impl ShlAssign<&usize> for i32
impl ShlAssign<usize> for i64
impl ShlAssign<&usize> for i64
impl ShlAssign<usize> for i128
impl ShlAssign<&usize> for i128
impl ShlAssign<usize> for isize
impl ShlAssign<&usize> for isize
impl<'lhs, const N: usize> Shl<usize> for &'lhs Simd<usize, N>
impl<'lhs, const N: usize> Shl<&usize> for &'lhs Simd<usize, N>
```

## `Simd` vectors

```rust
impl<const N: usize> Shl<usize> for Simd<usize, N>
impl<const N: usize> Shl<&usize> for Simd<usize, N>
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1485).
