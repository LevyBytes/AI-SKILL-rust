# Shifting other integers by a `u64` with `Shr` and `ShrAssign`

## Integer types

```rust
impl Shr<u64> for u8
impl Shr<u64> for &u8
impl Shr<&u64> for u8
impl Shr<&u64> for &u8
impl Shr<u64> for u16
impl Shr<u64> for &u16
impl Shr<&u64> for u16
impl Shr<&u64> for &u16
impl Shr<u64> for u32
impl Shr<u64> for &u32
impl Shr<&u64> for u32
impl Shr<&u64> for &u32
impl Shr<u64> for u128
impl Shr<u64> for &u128
impl Shr<&u64> for u128
impl Shr<&u64> for &u128
impl Shr<u64> for usize
impl Shr<u64> for &usize
impl Shr<&u64> for usize
impl Shr<&u64> for &usize
impl Shr<u64> for i8
impl Shr<u64> for &i8
impl Shr<&u64> for i8
impl Shr<&u64> for &i8
impl Shr<u64> for i16
impl Shr<u64> for &i16
impl Shr<&u64> for i16
impl Shr<&u64> for &i16
impl Shr<u64> for i32
impl Shr<u64> for &i32
impl Shr<&u64> for i32
impl Shr<&u64> for &i32
impl Shr<u64> for i64
impl Shr<u64> for &i64
impl Shr<&u64> for i64
impl Shr<&u64> for &i64
impl Shr<u64> for i128
impl Shr<u64> for &i128
impl Shr<&u64> for i128
impl Shr<&u64> for &i128
impl Shr<u64> for isize
impl Shr<u64> for &isize
impl Shr<&u64> for isize
impl Shr<&u64> for &isize
impl ShrAssign<u64> for u8
impl ShrAssign<&u64> for u8
impl ShrAssign<u64> for u16
impl ShrAssign<&u64> for u16
impl ShrAssign<u64> for u32
impl ShrAssign<&u64> for u32
impl ShrAssign<u64> for u128
impl ShrAssign<&u64> for u128
impl ShrAssign<u64> for usize
impl ShrAssign<&u64> for usize
impl ShrAssign<u64> for i8
impl ShrAssign<&u64> for i8
impl ShrAssign<u64> for i16
impl ShrAssign<&u64> for i16
impl ShrAssign<u64> for i32
impl ShrAssign<&u64> for i32
impl ShrAssign<u64> for i64
impl ShrAssign<&u64> for i64
impl ShrAssign<u64> for i128
impl ShrAssign<&u64> for i128
impl ShrAssign<u64> for isize
impl ShrAssign<&u64> for isize
impl<'lhs, const N: usize> Shr<u64> for &'lhs Simd<u64, N>
impl<'lhs, const N: usize> Shr<&u64> for &'lhs Simd<u64, N>
```

## `Simd` vectors

```rust
impl<const N: usize> Shr<u64> for Simd<u64, N>
impl<const N: usize> Shr<&u64> for Simd<u64, N>
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1457).
