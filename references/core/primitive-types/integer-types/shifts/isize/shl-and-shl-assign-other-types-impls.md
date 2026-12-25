# Shifting other integers by an `isize` with `Shl` and `ShlAssign`

## Integer types

```rust
impl Shl<isize> for u8
impl Shl<isize> for &u8
impl Shl<&isize> for u8
impl Shl<&isize> for &u8
impl Shl<isize> for u16
impl Shl<isize> for &u16
impl Shl<&isize> for u16
impl Shl<&isize> for &u16
impl Shl<isize> for u32
impl Shl<isize> for &u32
impl Shl<&isize> for u32
impl Shl<&isize> for &u32
impl Shl<isize> for u64
impl Shl<isize> for &u64
impl Shl<&isize> for u64
impl Shl<&isize> for &u64
impl Shl<isize> for u128
impl Shl<isize> for &u128
impl Shl<&isize> for u128
impl Shl<&isize> for &u128
impl Shl<isize> for usize
impl Shl<isize> for &usize
impl Shl<&isize> for usize
impl Shl<&isize> for &usize
impl Shl<isize> for i8
impl Shl<isize> for &i8
impl Shl<&isize> for i8
impl Shl<&isize> for &i8
impl Shl<isize> for i16
impl Shl<isize> for &i16
impl Shl<&isize> for i16
impl Shl<&isize> for &i16
impl Shl<isize> for i32
impl Shl<isize> for &i32
impl Shl<&isize> for i32
impl Shl<&isize> for &i32
impl Shl<isize> for i64
impl Shl<isize> for &i64
impl Shl<&isize> for i64
impl Shl<&isize> for &i64
impl Shl<isize> for i128
impl Shl<isize> for &i128
impl Shl<&isize> for i128
impl Shl<&isize> for &i128
impl ShlAssign<isize> for u8
impl ShlAssign<&isize> for u8
impl ShlAssign<isize> for u16
impl ShlAssign<&isize> for u16
impl ShlAssign<isize> for u32
impl ShlAssign<&isize> for u32
impl ShlAssign<isize> for u64
impl ShlAssign<&isize> for u64
impl ShlAssign<isize> for u128
impl ShlAssign<&isize> for u128
impl ShlAssign<isize> for usize
impl ShlAssign<&isize> for usize
impl ShlAssign<isize> for i8
impl ShlAssign<&isize> for i8
impl ShlAssign<isize> for i16
impl ShlAssign<&isize> for i16
impl ShlAssign<isize> for i32
impl ShlAssign<&isize> for i32
impl ShlAssign<isize> for i64
impl ShlAssign<&isize> for i64
impl ShlAssign<isize> for i128
impl ShlAssign<&isize> for i128
impl<'lhs, const N: usize> Shl<isize> for &'lhs Simd<isize, N>
impl<'lhs, const N: usize> Shl<&isize> for &'lhs Simd<isize, N>
```

## `Simd` vectors

```rust
impl<const N: usize> Shl<isize> for Simd<isize, N>
impl<const N: usize> Shl<&isize> for Simd<isize, N>
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1475).
