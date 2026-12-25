# Shifting other integers by a `u32` with `Shl` and `ShlAssign`

## Integer types

```rust
impl Shl<u32> for u8
impl Shl<u32> for &u8
impl Shl<&u32> for u8
impl Shl<&u32> for &u8
impl Shl<u32> for u16
impl Shl<u32> for &u16
impl Shl<&u32> for u16
impl Shl<&u32> for &u16
impl Shl<u32> for u64
impl Shl<u32> for &u64
impl Shl<&u32> for u64
impl Shl<&u32> for &u64
impl Shl<u32> for u128
impl Shl<u32> for &u128
impl Shl<&u32> for u128
impl Shl<&u32> for &u128
impl Shl<u32> for usize
impl Shl<u32> for &usize
impl Shl<&u32> for usize
impl Shl<&u32> for &usize
impl Shl<u32> for i8
impl Shl<u32> for &i8
impl Shl<&u32> for i8
impl Shl<&u32> for &i8
impl Shl<u32> for i16
impl Shl<u32> for &i16
impl Shl<&u32> for i16
impl Shl<&u32> for &i16
impl Shl<u32> for i32
impl Shl<u32> for &i32
impl Shl<&u32> for i32
impl Shl<&u32> for &i32
impl Shl<u32> for i64
impl Shl<u32> for &i64
impl Shl<&u32> for i64
impl Shl<&u32> for &i64
impl Shl<u32> for i128
impl Shl<u32> for &i128
impl Shl<&u32> for i128
impl Shl<&u32> for &i128
impl Shl<u32> for isize
impl Shl<u32> for &isize
impl Shl<&u32> for isize
impl Shl<&u32> for &isize
impl ShlAssign<u32> for u8
impl ShlAssign<&u32> for u8
impl ShlAssign<u32> for u16
impl ShlAssign<&u32> for u16
impl ShlAssign<u32> for u64
impl ShlAssign<&u32> for u64
impl ShlAssign<u32> for u128
impl ShlAssign<&u32> for u128
impl ShlAssign<u32> for usize
impl ShlAssign<&u32> for usize
impl ShlAssign<u32> for i8
impl ShlAssign<&u32> for i8
impl ShlAssign<u32> for i16
impl ShlAssign<&u32> for i16
impl ShlAssign<u32> for i32
impl ShlAssign<&u32> for i32
impl ShlAssign<u32> for i64
impl ShlAssign<&u32> for i64
impl ShlAssign<u32> for i128
impl ShlAssign<&u32> for i128
impl ShlAssign<u32> for isize
impl ShlAssign<&u32> for isize
impl<'lhs, const N: usize> Shl<u32> for &'lhs Simd<u32, N>
impl<'lhs, const N: usize> Shl<&u32> for &'lhs Simd<u32, N>
```

## `Simd` vectors

```rust
impl<const N: usize> Shl<u32> for Simd<u32, N>
impl<const N: usize> Shl<&u32> for Simd<u32, N>
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1451).
