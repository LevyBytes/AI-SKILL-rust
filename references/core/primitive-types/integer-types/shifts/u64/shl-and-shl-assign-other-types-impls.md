# Shifting other integers by a `u64` with `Shl` and `ShlAssign`

## Integer types

```rust
impl Shl<u64> for u8
impl Shl<u64> for &u8
impl Shl<&u64> for u8
impl Shl<&u64> for &u8
impl Shl<u64> for u16
impl Shl<u64> for &u16
impl Shl<&u64> for u16
impl Shl<&u64> for &u16
impl Shl<u64> for u32
impl Shl<u64> for &u32
impl Shl<&u64> for u32
impl Shl<&u64> for &u32
impl Shl<u64> for u128
impl Shl<u64> for &u128
impl Shl<&u64> for u128
impl Shl<&u64> for &u128
impl Shl<u64> for usize
impl Shl<u64> for &usize
impl Shl<&u64> for usize
impl Shl<&u64> for &usize
impl Shl<u64> for i8
impl Shl<u64> for &i8
impl Shl<&u64> for i8
impl Shl<&u64> for &i8
impl Shl<u64> for i16
impl Shl<u64> for &i16
impl Shl<&u64> for i16
impl Shl<&u64> for &i16
impl Shl<u64> for i32
impl Shl<u64> for &i32
impl Shl<&u64> for i32
impl Shl<&u64> for &i32
impl Shl<u64> for i64
impl Shl<u64> for &i64
impl Shl<&u64> for i64
impl Shl<&u64> for &i64
impl Shl<u64> for i128
impl Shl<u64> for &i128
impl Shl<&u64> for i128
impl Shl<&u64> for &i128
impl Shl<u64> for isize
impl Shl<u64> for &isize
impl Shl<&u64> for isize
impl Shl<&u64> for &isize
impl ShlAssign<u64> for u8
impl ShlAssign<&u64> for u8
impl ShlAssign<u64> for u16
impl ShlAssign<&u64> for u16
impl ShlAssign<u64> for u32
impl ShlAssign<&u64> for u32
impl ShlAssign<u64> for u128
impl ShlAssign<&u64> for u128
impl ShlAssign<u64> for usize
impl ShlAssign<&u64> for usize
impl ShlAssign<u64> for i8
impl ShlAssign<&u64> for i8
impl ShlAssign<u64> for i16
impl ShlAssign<&u64> for i16
impl ShlAssign<u64> for i32
impl ShlAssign<&u64> for i32
impl ShlAssign<u64> for i64
impl ShlAssign<&u64> for i64
impl ShlAssign<u64> for i128
impl ShlAssign<&u64> for i128
impl ShlAssign<u64> for isize
impl ShlAssign<&u64> for isize
impl<'lhs, const N: usize> Shl<u64> for &'lhs Simd<u64, N>
impl<'lhs, const N: usize> Shl<&u64> for &'lhs Simd<u64, N>
```

## `Simd` vectors

```rust
impl<const N: usize> Shl<u64> for Simd<u64, N>
impl<const N: usize> Shl<&u64> for Simd<u64, N>
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1457).
