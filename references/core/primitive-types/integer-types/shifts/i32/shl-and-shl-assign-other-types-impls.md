# Shifting other integers by an `i32` with `Shl` and `ShlAssign`

## Integer types

```rust
impl Shl<i32> for u8
impl Shl<i32> for &u8
impl Shl<&i32> for u8
impl Shl<&i32> for &u8
impl Shl<i32> for u16
impl Shl<i32> for &u16
impl Shl<&i32> for u16
impl Shl<&i32> for &u16
impl Shl<i32> for u32
impl Shl<i32> for &u32
impl Shl<&i32> for u32
impl Shl<&i32> for &u32
impl Shl<i32> for u64
impl Shl<i32> for &u64
impl Shl<&i32> for u64
impl Shl<&i32> for &u64
impl Shl<i32> for u128
impl Shl<i32> for &u128
impl Shl<&i32> for u128
impl Shl<&i32> for &u128
impl Shl<i32> for usize
impl Shl<i32> for &usize
impl Shl<&i32> for usize
impl Shl<&i32> for &usize
impl Shl<i32> for i8
impl Shl<i32> for &i8
impl Shl<&i32> for i8
impl Shl<&i32> for &i8
impl Shl<i32> for i16
impl Shl<i32> for &i16
impl Shl<&i32> for i16
impl Shl<&i32> for &i16
impl Shl<i32> for i64
impl Shl<i32> for &i64
impl Shl<&i32> for i64
impl Shl<&i32> for &i64
impl Shl<i32> for i128
impl Shl<i32> for &i128
impl Shl<&i32> for i128
impl Shl<&i32> for &i128
impl Shl<i32> for isize
impl Shl<i32> for &isize
impl Shl<&i32> for isize
impl Shl<&i32> for &isize
impl ShlAssign<i32> for u8
impl ShlAssign<&i32> for u8
impl ShlAssign<i32> for u16
impl ShlAssign<&i32> for u16
impl ShlAssign<i32> for u32
impl ShlAssign<&i32> for u32
impl ShlAssign<i32> for u64
impl ShlAssign<&i32> for u64
impl ShlAssign<i32> for u128
impl ShlAssign<&i32> for u128
impl ShlAssign<i32> for usize
impl ShlAssign<&i32> for usize
impl ShlAssign<i32> for i8
impl ShlAssign<&i32> for i8
impl ShlAssign<i32> for i16
impl ShlAssign<&i32> for i16
impl ShlAssign<i32> for i64
impl ShlAssign<&i32> for i64
impl ShlAssign<i32> for i128
impl ShlAssign<&i32> for i128
impl ShlAssign<i32> for isize
impl ShlAssign<&i32> for isize
impl<'lhs, const N: usize> Shl<i32> for &'lhs Simd<i32, N>
impl<'lhs, const N: usize> Shl<&i32> for &'lhs Simd<i32, N>
```

## `Simd` vectors

```rust
impl<const N: usize> Shl<i32> for Simd<i32, N>
impl<const N: usize> Shl<&i32> for Simd<i32, N>
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1409).
