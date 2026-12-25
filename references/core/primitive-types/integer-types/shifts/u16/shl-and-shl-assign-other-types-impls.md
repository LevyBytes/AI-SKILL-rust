# Shifting other integers by a `u16` with `Shl` and `ShlAssign`

## Integer types

```rust
impl Shl<u16> for u8
impl Shl<u16> for &u8
impl Shl<&u16> for u8
impl Shl<&u16> for &u8
impl Shl<u16> for u32
impl Shl<u16> for &u32
impl Shl<&u16> for u32
impl Shl<&u16> for &u32
impl Shl<u16> for u64
impl Shl<u16> for &u64
impl Shl<&u16> for u64
impl Shl<&u16> for &u64
impl Shl<u16> for u128
impl Shl<u16> for &u128
impl Shl<&u16> for u128
impl Shl<&u16> for &u128
impl Shl<u16> for usize
impl Shl<u16> for &usize
impl Shl<&u16> for usize
impl Shl<&u16> for &usize
impl Shl<u16> for i8
impl Shl<u16> for &i8
impl Shl<&u16> for i8
impl Shl<&u16> for &i8
impl Shl<u16> for i16
impl Shl<u16> for &i16
impl Shl<&u16> for i16
impl Shl<&u16> for &i16
impl Shl<u16> for i32
impl Shl<u16> for &i32
impl Shl<&u16> for i32
impl Shl<&u16> for &i32
impl Shl<u16> for i64
impl Shl<u16> for &i64
impl Shl<&u16> for i64
impl Shl<&u16> for &i64
impl Shl<u16> for i128
impl Shl<u16> for &i128
impl Shl<&u16> for i128
impl Shl<&u16> for &i128
impl Shl<u16> for isize
impl Shl<u16> for &isize
impl Shl<&u16> for isize
impl Shl<&u16> for &isize
impl ShlAssign<u16> for u8
impl ShlAssign<&u16> for u8
impl ShlAssign<u16> for u32
impl ShlAssign<&u16> for u32
impl ShlAssign<u16> for u64
impl ShlAssign<&u16> for u64
impl ShlAssign<u16> for u128
impl ShlAssign<&u16> for u128
impl ShlAssign<u16> for usize
impl ShlAssign<&u16> for usize
impl ShlAssign<u16> for i8
impl ShlAssign<&u16> for i8
impl ShlAssign<u16> for i16
impl ShlAssign<&u16> for i16
impl ShlAssign<u16> for i32
impl ShlAssign<&u16> for i32
impl ShlAssign<u16> for i64
impl ShlAssign<&u16> for i64
impl ShlAssign<u16> for i128
impl ShlAssign<&u16> for i128
impl ShlAssign<u16> for isize
impl ShlAssign<&u16> for isize
impl<'lhs, const N: usize> Shl<u16> for &'lhs Simd<u16, N>
impl<'lhs, const N: usize> Shl<&u16> for &'lhs Simd<u16, N>
```

## `Simd` vectors

```rust
impl<const N: usize> Shl<u16> for Simd<u16, N>
impl<const N: usize> Shl<&u16> for Simd<u16, N>
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1445).
