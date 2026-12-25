# Shifting other integers by an `i16` with `Shr` and `ShrAssign`

## Integer types

```rust
impl Shr<i16> for u8
impl Shr<i16> for &u8
impl Shr<&i16> for u8
impl Shr<&i16> for &u8
impl Shr<i16> for u16
impl Shr<i16> for &u16
impl Shr<&i16> for u16
impl Shr<&i16> for &u16
impl Shr<i16> for u32
impl Shr<i16> for &u32
impl Shr<&i16> for u32
impl Shr<&i16> for &u32
impl Shr<i16> for u64
impl Shr<i16> for &u64
impl Shr<&i16> for u64
impl Shr<&i16> for &u64
impl Shr<i16> for u128
impl Shr<i16> for &u128
impl Shr<&i16> for u128
impl Shr<&i16> for &u128
impl Shr<i16> for usize
impl Shr<i16> for &usize
impl Shr<&i16> for usize
impl Shr<&i16> for &usize
impl Shr<i16> for i8
impl Shr<i16> for &i8
impl Shr<&i16> for i8
impl Shr<&i16> for &i8
impl Shr<i16> for i32
impl Shr<i16> for &i32
impl Shr<&i16> for i32
impl Shr<&i16> for &i32
impl Shr<i16> for i64
impl Shr<i16> for &i64
impl Shr<&i16> for i64
impl Shr<&i16> for &i64
impl Shr<i16> for i128
impl Shr<i16> for &i128
impl Shr<&i16> for i128
impl Shr<&i16> for &i128
impl Shr<i16> for isize
impl Shr<i16> for &isize
impl Shr<&i16> for isize
impl Shr<&i16> for &isize
impl ShrAssign<i16> for u8
impl ShrAssign<&i16> for u8
impl ShrAssign<i16> for u16
impl ShrAssign<&i16> for u16
impl ShrAssign<i16> for u32
impl ShrAssign<&i16> for u32
impl ShrAssign<i16> for u64
impl ShrAssign<&i16> for u64
impl ShrAssign<i16> for u128
impl ShrAssign<&i16> for u128
impl ShrAssign<i16> for usize
impl ShrAssign<&i16> for usize
impl ShrAssign<i16> for i8
impl ShrAssign<&i16> for i8
impl ShrAssign<i16> for i32
impl ShrAssign<&i16> for i32
impl ShrAssign<i16> for i64
impl ShrAssign<&i16> for i64
impl ShrAssign<i16> for i128
impl ShrAssign<&i16> for i128
impl ShrAssign<i16> for isize
impl ShrAssign<&i16> for isize
impl<'lhs, const N: usize> Shr<i16> for &'lhs Simd<i16, N>
impl<'lhs, const N: usize> Shr<&i16> for &'lhs Simd<i16, N>
```

## `Simd` vectors

```rust
impl<const N: usize> Shr<i16> for Simd<i16, N>
impl<const N: usize> Shr<&i16> for Simd<i16, N>
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1403).
