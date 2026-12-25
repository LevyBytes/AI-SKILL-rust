# Shifting other integers by an `i64` with `Shr` and `ShrAssign`

## Integer types

```rust
impl Shr<i64> for u8
impl Shr<i64> for &u8
impl Shr<&i64> for u8
impl Shr<&i64> for &u8
impl Shr<i64> for u16
impl Shr<i64> for &u16
impl Shr<&i64> for u16
impl Shr<&i64> for &u16
impl Shr<i64> for u32
impl Shr<i64> for &u32
impl Shr<&i64> for u32
impl Shr<&i64> for &u32
impl Shr<i64> for u64
impl Shr<i64> for &u64
impl Shr<&i64> for u64
impl Shr<&i64> for &u64
impl Shr<i64> for u128
impl Shr<i64> for &u128
impl Shr<&i64> for u128
impl Shr<&i64> for &u128
impl Shr<i64> for usize
impl Shr<i64> for &usize
impl Shr<&i64> for usize
impl Shr<&i64> for &usize
impl Shr<i64> for i8
impl Shr<i64> for &i8
impl Shr<&i64> for i8
impl Shr<&i64> for &i8
impl Shr<i64> for i16
impl Shr<i64> for &i16
impl Shr<&i64> for i16
impl Shr<&i64> for &i16
impl Shr<i64> for i32
impl Shr<i64> for &i32
impl Shr<&i64> for i32
impl Shr<&i64> for &i32
impl Shr<i64> for i128
impl Shr<i64> for &i128
impl Shr<&i64> for i128
impl Shr<&i64> for &i128
impl Shr<i64> for isize
impl Shr<i64> for &isize
impl Shr<&i64> for isize
impl Shr<&i64> for &isize
impl ShrAssign<i64> for u8
impl ShrAssign<&i64> for u8
impl ShrAssign<i64> for u16
impl ShrAssign<&i64> for u16
impl ShrAssign<i64> for u32
impl ShrAssign<&i64> for u32
impl ShrAssign<i64> for u64
impl ShrAssign<&i64> for u64
impl ShrAssign<i64> for u128
impl ShrAssign<&i64> for u128
impl ShrAssign<i64> for usize
impl ShrAssign<&i64> for usize
impl ShrAssign<i64> for i8
impl ShrAssign<&i64> for i8
impl ShrAssign<i64> for i16
impl ShrAssign<&i64> for i16
impl ShrAssign<i64> for i32
impl ShrAssign<&i64> for i32
impl ShrAssign<i64> for i128
impl ShrAssign<&i64> for i128
impl ShrAssign<i64> for isize
impl ShrAssign<&i64> for isize
impl<'lhs, const N: usize> Shr<i64> for &'lhs Simd<i64, N>
impl<'lhs, const N: usize> Shr<&i64> for &'lhs Simd<i64, N>
```

## `Simd` vectors

```rust
impl<const N: usize> Shr<i64> for Simd<i64, N>
impl<const N: usize> Shr<&i64> for Simd<i64, N>
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1415).
