# Shifting other integers by an `i64` with `Shl` and `ShlAssign`

## Integer types

```rust
impl Shl<i64> for u8
impl Shl<i64> for &u8
impl Shl<&i64> for u8
impl Shl<&i64> for &u8
impl Shl<i64> for u16
impl Shl<i64> for &u16
impl Shl<&i64> for u16
impl Shl<&i64> for &u16
impl Shl<i64> for u32
impl Shl<i64> for &u32
impl Shl<&i64> for u32
impl Shl<&i64> for &u32
impl Shl<i64> for u64
impl Shl<i64> for &u64
impl Shl<&i64> for u64
impl Shl<&i64> for &u64
impl Shl<i64> for u128
impl Shl<i64> for &u128
impl Shl<&i64> for u128
impl Shl<&i64> for &u128
impl Shl<i64> for usize
impl Shl<i64> for &usize
impl Shl<&i64> for usize
impl Shl<&i64> for &usize
impl Shl<i64> for i8
impl Shl<i64> for &i8
impl Shl<&i64> for i8
impl Shl<&i64> for &i8
impl Shl<i64> for i16
impl Shl<i64> for &i16
impl Shl<&i64> for i16
impl Shl<&i64> for &i16
impl Shl<i64> for i32
impl Shl<i64> for &i32
impl Shl<&i64> for i32
impl Shl<&i64> for &i32
impl Shl<i64> for i128
impl Shl<i64> for &i128
impl Shl<&i64> for i128
impl Shl<&i64> for &i128
impl Shl<i64> for isize
impl Shl<i64> for &isize
impl Shl<&i64> for isize
impl Shl<&i64> for &isize
impl ShlAssign<i64> for u8
impl ShlAssign<&i64> for u8
impl ShlAssign<i64> for u16
impl ShlAssign<&i64> for u16
impl ShlAssign<i64> for u32
impl ShlAssign<&i64> for u32
impl ShlAssign<i64> for u64
impl ShlAssign<&i64> for u64
impl ShlAssign<i64> for u128
impl ShlAssign<&i64> for u128
impl ShlAssign<i64> for usize
impl ShlAssign<&i64> for usize
impl ShlAssign<i64> for i8
impl ShlAssign<&i64> for i8
impl ShlAssign<i64> for i16
impl ShlAssign<&i64> for i16
impl ShlAssign<i64> for i32
impl ShlAssign<&i64> for i32
impl ShlAssign<i64> for i128
impl ShlAssign<&i64> for i128
impl ShlAssign<i64> for isize
impl ShlAssign<&i64> for isize
impl<'lhs, const N: usize> Shl<i64> for &'lhs Simd<i64, N>
impl<'lhs, const N: usize> Shl<&i64> for &'lhs Simd<i64, N>
```

## `Simd` vectors

```rust
impl<const N: usize> Shl<i64> for Simd<i64, N>
impl<const N: usize> Shl<&i64> for Simd<i64, N>
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1415).
