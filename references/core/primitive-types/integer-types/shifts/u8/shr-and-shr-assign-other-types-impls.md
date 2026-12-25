# Shifting other integers by a `u8` with `Shr` and `ShrAssign`

## Integer types

```rust
impl Shr<u8> for u16
impl Shr<u8> for &u16
impl Shr<&u8> for u16
impl Shr<&u8> for &u16
impl Shr<u8> for u32
impl Shr<u8> for &u32
impl Shr<&u8> for u32
impl Shr<&u8> for &u32
impl Shr<u8> for u64
impl Shr<u8> for &u64
impl Shr<&u8> for u64
impl Shr<&u8> for &u64
impl Shr<u8> for u128
impl Shr<u8> for &u128
impl Shr<&u8> for u128
impl Shr<&u8> for &u128
impl Shr<u8> for usize
impl Shr<u8> for &usize
impl Shr<&u8> for usize
impl Shr<&u8> for &usize
impl Shr<u8> for i8
impl Shr<u8> for &i8
impl Shr<&u8> for i8
impl Shr<&u8> for &i8
impl Shr<u8> for i16
impl Shr<u8> for &i16
impl Shr<&u8> for i16
impl Shr<&u8> for &i16
impl Shr<u8> for i32
impl Shr<u8> for &i32
impl Shr<&u8> for i32
impl Shr<&u8> for &i32
impl Shr<u8> for i64
impl Shr<u8> for &i64
impl Shr<&u8> for i64
impl Shr<&u8> for &i64
impl Shr<u8> for i128
impl Shr<u8> for &i128
impl Shr<&u8> for i128
impl Shr<&u8> for &i128
impl Shr<u8> for isize
impl Shr<u8> for &isize
impl Shr<&u8> for isize
impl Shr<&u8> for &isize
impl ShrAssign<u8> for u16
impl ShrAssign<&u8> for u16
impl ShrAssign<u8> for u32
impl ShrAssign<&u8> for u32
impl ShrAssign<u8> for u64
impl ShrAssign<&u8> for u64
impl ShrAssign<u8> for u128
impl ShrAssign<&u8> for u128
impl ShrAssign<u8> for usize
impl ShrAssign<&u8> for usize
impl ShrAssign<u8> for i8
impl ShrAssign<&u8> for i8
impl ShrAssign<u8> for i16
impl ShrAssign<&u8> for i16
impl ShrAssign<u8> for i32
impl ShrAssign<&u8> for i32
impl ShrAssign<u8> for i64
impl ShrAssign<&u8> for i64
impl ShrAssign<u8> for i128
impl ShrAssign<&u8> for i128
impl ShrAssign<u8> for isize
impl ShrAssign<&u8> for isize
impl<'lhs, const N: usize> Shr<u8> for &'lhs Simd<u8, N>
impl<'lhs, const N: usize> Shr<&u8> for &'lhs Simd<u8, N>
```

## `Simd` vectors

```rust
impl<const N: usize> Shr<u8> for Simd<u8, N>
impl<const N: usize> Shr<&u8> for Simd<u8, N>
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1439).
