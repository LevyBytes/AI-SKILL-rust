# Shifting other integers by an `i16` with `Shl` and `ShlAssign`

## Integer types

```rust
impl Shl<i16> for u8
impl Shl<i16> for &u8
impl Shl<&i16> for u8
impl Shl<&i16> for &u8
impl Shl<i16> for u16
impl Shl<i16> for &u16
impl Shl<&i16> for u16
impl Shl<&i16> for &u16
impl Shl<i16> for u32
impl Shl<i16> for &u32
impl Shl<&i16> for u32
impl Shl<&i16> for &u32
impl Shl<i16> for u64
impl Shl<i16> for &u64
impl Shl<&i16> for u64
impl Shl<&i16> for &u64
impl Shl<i16> for u128
impl Shl<i16> for &u128
impl Shl<&i16> for u128
impl Shl<&i16> for &u128
impl Shl<i16> for usize
impl Shl<i16> for &usize
impl Shl<&i16> for usize
impl Shl<&i16> for &usize
impl Shl<i16> for i8
impl Shl<i16> for &i8
impl Shl<&i16> for i8
impl Shl<&i16> for &i8
impl Shl<i16> for i32
impl Shl<i16> for &i32
impl Shl<&i16> for i32
impl Shl<&i16> for &i32
impl Shl<i16> for i64
impl Shl<i16> for &i64
impl Shl<&i16> for i64
impl Shl<&i16> for &i64
impl Shl<i16> for i128
impl Shl<i16> for &i128
impl Shl<&i16> for i128
impl Shl<&i16> for &i128
impl Shl<i16> for isize
impl Shl<i16> for &isize
impl Shl<&i16> for isize
impl Shl<&i16> for &isize
impl ShlAssign<i16> for u8
impl ShlAssign<&i16> for u8
impl ShlAssign<i16> for u16
impl ShlAssign<&i16> for u16
impl ShlAssign<i16> for u32
impl ShlAssign<&i16> for u32
impl ShlAssign<i16> for u64
impl ShlAssign<&i16> for u64
impl ShlAssign<i16> for u128
impl ShlAssign<&i16> for u128
impl ShlAssign<i16> for usize
impl ShlAssign<&i16> for usize
impl ShlAssign<i16> for i8
impl ShlAssign<&i16> for i8
impl ShlAssign<i16> for i32
impl ShlAssign<&i16> for i32
impl ShlAssign<i16> for i64
impl ShlAssign<&i16> for i64
impl ShlAssign<i16> for i128
impl ShlAssign<&i16> for i128
impl ShlAssign<i16> for isize
impl ShlAssign<&i16> for isize
impl<'lhs, const N: usize> Shl<i16> for &'lhs Simd<i16, N>
impl<'lhs, const N: usize> Shl<&i16> for &'lhs Simd<i16, N>
```

## `Simd` vectors

```rust
impl<const N: usize> Shl<i16> for Simd<i16, N>
impl<const N: usize> Shl<&i16> for Simd<i16, N>
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1403).
