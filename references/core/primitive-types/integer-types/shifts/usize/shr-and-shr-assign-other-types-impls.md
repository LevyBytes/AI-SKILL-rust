# Shifting other integers by a `usize` with `Shr` and `ShrAssign`

## Integer types

```rust
impl Shr<usize> for u8
impl Shr<usize> for &u8
impl Shr<&usize> for u8
impl Shr<&usize> for &u8
impl Shr<usize> for u16
impl Shr<usize> for &u16
impl Shr<&usize> for u16
impl Shr<&usize> for &u16
impl Shr<usize> for u32
impl Shr<usize> for &u32
impl Shr<&usize> for u32
impl Shr<&usize> for &u32
impl Shr<usize> for u64
impl Shr<usize> for &u64
impl Shr<&usize> for u64
impl Shr<&usize> for &u64
impl Shr<usize> for u128
impl Shr<usize> for &u128
impl Shr<&usize> for u128
impl Shr<&usize> for &u128
impl Shr<usize> for i8
impl Shr<usize> for &i8
impl Shr<&usize> for i8
impl Shr<&usize> for &i8
impl Shr<usize> for i16
impl Shr<usize> for &i16
impl Shr<&usize> for i16
impl Shr<&usize> for &i16
impl Shr<usize> for i32
impl Shr<usize> for &i32
impl Shr<&usize> for i32
impl Shr<&usize> for &i32
impl Shr<usize> for i64
impl Shr<usize> for &i64
impl Shr<&usize> for i64
impl Shr<&usize> for &i64
impl Shr<usize> for i128
impl Shr<usize> for &i128
impl Shr<&usize> for i128
impl Shr<&usize> for &i128
impl Shr<usize> for isize
impl Shr<usize> for &isize
impl Shr<&usize> for isize
impl Shr<&usize> for &isize
impl ShrAssign<usize> for u8
impl ShrAssign<&usize> for u8
impl ShrAssign<usize> for u16
impl ShrAssign<&usize> for u16
impl ShrAssign<usize> for u32
impl ShrAssign<&usize> for u32
impl ShrAssign<usize> for u64
impl ShrAssign<&usize> for u64
impl ShrAssign<usize> for u128
impl ShrAssign<&usize> for u128
impl ShrAssign<usize> for i8
impl ShrAssign<&usize> for i8
impl ShrAssign<usize> for i16
impl ShrAssign<&usize> for i16
impl ShrAssign<usize> for i32
impl ShrAssign<&usize> for i32
impl ShrAssign<usize> for i64
impl ShrAssign<&usize> for i64
impl ShrAssign<usize> for i128
impl ShrAssign<&usize> for i128
impl ShrAssign<usize> for isize
impl ShrAssign<&usize> for isize
impl<'lhs, const N: usize> Shr<usize> for &'lhs Simd<usize, N>
impl<'lhs, const N: usize> Shr<&usize> for &'lhs Simd<usize, N>
```

## `Simd` vectors

```rust
impl<const N: usize> Shr<usize> for Simd<usize, N>
impl<const N: usize> Shr<&usize> for Simd<usize, N>
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1485).
