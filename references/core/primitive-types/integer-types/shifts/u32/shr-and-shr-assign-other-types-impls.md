# Shifting other integers by a `u32` with `Shr` and `ShrAssign`

## Integer types

```rust
impl Shr<u32> for u8
impl Shr<u32> for &u8
impl Shr<&u32> for u8
impl Shr<&u32> for &u8
impl Shr<u32> for u16
impl Shr<u32> for &u16
impl Shr<&u32> for u16
impl Shr<&u32> for &u16
impl Shr<u32> for u64
impl Shr<u32> for &u64
impl Shr<&u32> for u64
impl Shr<&u32> for &u64
impl Shr<u32> for u128
impl Shr<u32> for &u128
impl Shr<&u32> for u128
impl Shr<&u32> for &u128
impl Shr<u32> for usize
impl Shr<u32> for &usize
impl Shr<&u32> for usize
impl Shr<&u32> for &usize
impl Shr<u32> for i8
impl Shr<u32> for &i8
impl Shr<&u32> for i8
impl Shr<&u32> for &i8
impl Shr<u32> for i16
impl Shr<u32> for &i16
impl Shr<&u32> for i16
impl Shr<&u32> for &i16
impl Shr<u32> for i32
impl Shr<u32> for &i32
impl Shr<&u32> for i32
impl Shr<&u32> for &i32
impl Shr<u32> for i64
impl Shr<u32> for &i64
impl Shr<&u32> for i64
impl Shr<&u32> for &i64
impl Shr<u32> for i128
impl Shr<u32> for &i128
impl Shr<&u32> for i128
impl Shr<&u32> for &i128
impl Shr<u32> for isize
impl Shr<u32> for &isize
impl Shr<&u32> for isize
impl Shr<&u32> for &isize
impl ShrAssign<u32> for u8
impl ShrAssign<&u32> for u8
impl ShrAssign<u32> for u16
impl ShrAssign<&u32> for u16
impl ShrAssign<u32> for u64
impl ShrAssign<&u32> for u64
impl ShrAssign<u32> for u128
impl ShrAssign<&u32> for u128
impl ShrAssign<u32> for usize
impl ShrAssign<&u32> for usize
impl ShrAssign<u32> for i8
impl ShrAssign<&u32> for i8
impl ShrAssign<u32> for i16
impl ShrAssign<&u32> for i16
impl ShrAssign<u32> for i32
impl ShrAssign<&u32> for i32
impl ShrAssign<u32> for i64
impl ShrAssign<&u32> for i64
impl ShrAssign<u32> for i128
impl ShrAssign<&u32> for i128
impl ShrAssign<u32> for isize
impl ShrAssign<&u32> for isize
impl<'lhs, const N: usize> Shr<u32> for &'lhs Simd<u32, N>
impl<'lhs, const N: usize> Shr<&u32> for &'lhs Simd<u32, N>
```

## `Simd` vectors

```rust
impl<const N: usize> Shr<u32> for Simd<u32, N>
impl<const N: usize> Shr<&u32> for Simd<u32, N>
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1451).
