# Shifting other integers by an `i32` with `Shr` and `ShrAssign`

## Integer types

```rust
impl Shr<i32> for u8
impl Shr<i32> for &u8
impl Shr<&i32> for u8
impl Shr<&i32> for &u8
impl Shr<i32> for u16
impl Shr<i32> for &u16
impl Shr<&i32> for u16
impl Shr<&i32> for &u16
impl Shr<i32> for u32
impl Shr<i32> for &u32
impl Shr<&i32> for u32
impl Shr<&i32> for &u32
impl Shr<i32> for u64
impl Shr<i32> for &u64
impl Shr<&i32> for u64
impl Shr<&i32> for &u64
impl Shr<i32> for u128
impl Shr<i32> for &u128
impl Shr<&i32> for u128
impl Shr<&i32> for &u128
impl Shr<i32> for usize
impl Shr<i32> for &usize
impl Shr<&i32> for usize
impl Shr<&i32> for &usize
impl Shr<i32> for i8
impl Shr<i32> for &i8
impl Shr<&i32> for i8
impl Shr<&i32> for &i8
impl Shr<i32> for i16
impl Shr<i32> for &i16
impl Shr<&i32> for i16
impl Shr<&i32> for &i16
impl Shr<i32> for i64
impl Shr<i32> for &i64
impl Shr<&i32> for i64
impl Shr<&i32> for &i64
impl Shr<i32> for i128
impl Shr<i32> for &i128
impl Shr<&i32> for i128
impl Shr<&i32> for &i128
impl Shr<i32> for isize
impl Shr<i32> for &isize
impl Shr<&i32> for isize
impl Shr<&i32> for &isize
impl ShrAssign<i32> for u8
impl ShrAssign<&i32> for u8
impl ShrAssign<i32> for u16
impl ShrAssign<&i32> for u16
impl ShrAssign<i32> for u32
impl ShrAssign<&i32> for u32
impl ShrAssign<i32> for u64
impl ShrAssign<&i32> for u64
impl ShrAssign<i32> for u128
impl ShrAssign<&i32> for u128
impl ShrAssign<i32> for usize
impl ShrAssign<&i32> for usize
impl ShrAssign<i32> for i8
impl ShrAssign<&i32> for i8
impl ShrAssign<i32> for i16
impl ShrAssign<&i32> for i16
impl ShrAssign<i32> for i64
impl ShrAssign<&i32> for i64
impl ShrAssign<i32> for i128
impl ShrAssign<&i32> for i128
impl ShrAssign<i32> for isize
impl ShrAssign<&i32> for isize
impl<'lhs, const N: usize> Shr<i32> for &'lhs Simd<i32, N>
impl<'lhs, const N: usize> Shr<&i32> for &'lhs Simd<i32, N>
```

## `Simd` vectors

```rust
impl<const N: usize> Shr<i32> for Simd<i32, N>
impl<const N: usize> Shr<&i32> for Simd<i32, N>
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1409).
