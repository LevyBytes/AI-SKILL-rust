# Shifting other integers by an `i8` with `Shl` and `ShlAssign`

## Integer types

```rust
impl Shl<i8> for u8
impl Shl<i8> for &u8
impl Shl<&i8> for u8
impl Shl<&i8> for &u8
impl Shl<i8> for u16
impl Shl<i8> for &u16
impl Shl<&i8> for u16
impl Shl<&i8> for &u16
impl Shl<i8> for u32
impl Shl<i8> for &u32
impl Shl<&i8> for u32
impl Shl<&i8> for &u32
impl Shl<i8> for u64
impl Shl<i8> for &u64
impl Shl<&i8> for u64
impl Shl<&i8> for &u64
impl Shl<i8> for u128
impl Shl<i8> for &u128
impl Shl<&i8> for u128
impl Shl<&i8> for &u128
impl Shl<i8> for usize
impl Shl<i8> for &usize
impl Shl<&i8> for usize
impl Shl<&i8> for &usize
impl Shl<i8> for i16
impl Shl<i8> for &i16
impl Shl<&i8> for i16
impl Shl<&i8> for &i16
impl Shl<i8> for i32
impl Shl<i8> for &i32
impl Shl<&i8> for i32
impl Shl<&i8> for &i32
impl Shl<i8> for i64
impl Shl<i8> for &i64
impl Shl<&i8> for i64
impl Shl<&i8> for &i64
impl Shl<i8> for i128
impl Shl<i8> for &i128
impl Shl<&i8> for i128
impl Shl<&i8> for &i128
impl Shl<i8> for isize
impl Shl<i8> for &isize
impl Shl<&i8> for isize
impl Shl<&i8> for &isize
impl ShlAssign<i8> for u8
impl ShlAssign<&i8> for u8
impl ShlAssign<i8> for u16
impl ShlAssign<&i8> for u16
impl ShlAssign<i8> for u32
impl ShlAssign<&i8> for u32
impl ShlAssign<i8> for u64
impl ShlAssign<&i8> for u64
impl ShlAssign<i8> for u128
impl ShlAssign<&i8> for u128
impl ShlAssign<i8> for usize
impl ShlAssign<&i8> for usize
impl ShlAssign<i8> for i16
impl ShlAssign<&i8> for i16
impl ShlAssign<i8> for i32
impl ShlAssign<&i8> for i32
impl ShlAssign<i8> for i64
impl ShlAssign<&i8> for i64
impl ShlAssign<i8> for i128
impl ShlAssign<&i8> for i128
impl ShlAssign<i8> for isize
impl ShlAssign<&i8> for isize
impl<'lhs, const N: usize> Shl<i8> for &'lhs Simd<i8, N>
impl<'lhs, const N: usize> Shl<&i8> for &'lhs Simd<i8, N>
```

## `Simd` vectors

```rust
impl<const N: usize> Shl<i8> for Simd<i8, N>
impl<const N: usize> Shl<&i8> for Simd<i8, N>
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1397).
