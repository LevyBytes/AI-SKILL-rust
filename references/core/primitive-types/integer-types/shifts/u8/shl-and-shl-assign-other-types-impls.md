# Shifting other integers by a `u8` with `Shl` and `ShlAssign`

## Integer types

```rust
impl Shl<u8> for u16
impl Shl<u8> for &u16
impl Shl<&u8> for u16
impl Shl<&u8> for &u16
impl Shl<u8> for u32
impl Shl<u8> for &u32
impl Shl<&u8> for u32
impl Shl<&u8> for &u32
impl Shl<u8> for u64
impl Shl<u8> for &u64
impl Shl<&u8> for u64
impl Shl<&u8> for &u64
impl Shl<u8> for u128
impl Shl<u8> for &u128
impl Shl<&u8> for u128
impl Shl<&u8> for &u128
impl Shl<u8> for usize
impl Shl<u8> for &usize
impl Shl<&u8> for usize
impl Shl<&u8> for &usize
impl Shl<u8> for i8
impl Shl<u8> for &i8
impl Shl<&u8> for i8
impl Shl<&u8> for &i8
impl Shl<u8> for i16
impl Shl<u8> for &i16
impl Shl<&u8> for i16
impl Shl<&u8> for &i16
impl Shl<u8> for i32
impl Shl<u8> for &i32
impl Shl<&u8> for i32
impl Shl<&u8> for &i32
impl Shl<u8> for i64
impl Shl<u8> for &i64
impl Shl<&u8> for i64
impl Shl<&u8> for &i64
impl Shl<u8> for i128
impl Shl<u8> for &i128
impl Shl<&u8> for i128
impl Shl<&u8> for &i128
impl Shl<u8> for isize
impl Shl<u8> for &isize
impl Shl<&u8> for isize
impl Shl<&u8> for &isize
impl ShlAssign<u8> for u16
impl ShlAssign<&u8> for u16
impl ShlAssign<u8> for u32
impl ShlAssign<&u8> for u32
impl ShlAssign<u8> for u64
impl ShlAssign<&u8> for u64
impl ShlAssign<u8> for u128
impl ShlAssign<&u8> for u128
impl ShlAssign<u8> for usize
impl ShlAssign<&u8> for usize
impl ShlAssign<u8> for i8
impl ShlAssign<&u8> for i8
impl ShlAssign<u8> for i16
impl ShlAssign<&u8> for i16
impl ShlAssign<u8> for i32
impl ShlAssign<&u8> for i32
impl ShlAssign<u8> for i64
impl ShlAssign<&u8> for i64
impl ShlAssign<u8> for i128
impl ShlAssign<&u8> for i128
impl ShlAssign<u8> for isize
impl ShlAssign<&u8> for isize
impl<'lhs, const N: usize> Shl<u8> for &'lhs Simd<u8, N>
impl<'lhs, const N: usize> Shl<&u8> for &'lhs Simd<u8, N>
```

## `Simd` vectors

```rust
impl<const N: usize> Shl<u8> for Simd<u8, N>
impl<const N: usize> Shl<&u8> for Simd<u8, N>
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1439).
