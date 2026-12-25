# Shifting other integers by an `i8` with `Shr` and `ShrAssign`

## Integer types

```rust
impl Shr<i8> for u8
impl Shr<i8> for &u8
impl Shr<&i8> for u8
impl Shr<&i8> for &u8
impl Shr<i8> for u16
impl Shr<i8> for &u16
impl Shr<&i8> for u16
impl Shr<&i8> for &u16
impl Shr<i8> for u32
impl Shr<i8> for &u32
impl Shr<&i8> for u32
impl Shr<&i8> for &u32
impl Shr<i8> for u64
impl Shr<i8> for &u64
impl Shr<&i8> for u64
impl Shr<&i8> for &u64
impl Shr<i8> for u128
impl Shr<i8> for &u128
impl Shr<&i8> for u128
impl Shr<&i8> for &u128
impl Shr<i8> for usize
impl Shr<i8> for &usize
impl Shr<&i8> for usize
impl Shr<&i8> for &usize
impl Shr<i8> for i16
impl Shr<i8> for &i16
impl Shr<&i8> for i16
impl Shr<&i8> for &i16
impl Shr<i8> for i32
impl Shr<i8> for &i32
impl Shr<&i8> for i32
impl Shr<&i8> for &i32
impl Shr<i8> for i64
impl Shr<i8> for &i64
impl Shr<&i8> for i64
impl Shr<&i8> for &i64
impl Shr<i8> for i128
impl Shr<i8> for &i128
impl Shr<&i8> for i128
impl Shr<&i8> for &i128
impl Shr<i8> for isize
impl Shr<i8> for &isize
impl Shr<&i8> for isize
impl Shr<&i8> for &isize
impl ShrAssign<i8> for u8
impl ShrAssign<&i8> for u8
impl ShrAssign<i8> for u16
impl ShrAssign<&i8> for u16
impl ShrAssign<i8> for u32
impl ShrAssign<&i8> for u32
impl ShrAssign<i8> for u64
impl ShrAssign<&i8> for u64
impl ShrAssign<i8> for u128
impl ShrAssign<&i8> for u128
impl ShrAssign<i8> for usize
impl ShrAssign<&i8> for usize
impl ShrAssign<i8> for i16
impl ShrAssign<&i8> for i16
impl ShrAssign<i8> for i32
impl ShrAssign<&i8> for i32
impl ShrAssign<i8> for i64
impl ShrAssign<&i8> for i64
impl ShrAssign<i8> for i128
impl ShrAssign<&i8> for i128
impl ShrAssign<i8> for isize
impl ShrAssign<&i8> for isize
impl<'lhs, const N: usize> Shr<i8> for &'lhs Simd<i8, N>
impl<'lhs, const N: usize> Shr<&i8> for &'lhs Simd<i8, N>
```

## `Simd` vectors

```rust
impl<const N: usize> Shr<i8> for Simd<i8, N>
impl<const N: usize> Shr<&i8> for Simd<i8, N>
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1397).
