# Shifting other integers by a `u16` with `Shr` and `ShrAssign`

## Integer types

```rust
impl Shr<u16> for u8
impl Shr<u16> for &u8
impl Shr<&u16> for u8
impl Shr<&u16> for &u8
impl Shr<u16> for u32
impl Shr<u16> for &u32
impl Shr<&u16> for u32
impl Shr<&u16> for &u32
impl Shr<u16> for u64
impl Shr<u16> for &u64
impl Shr<&u16> for u64
impl Shr<&u16> for &u64
impl Shr<u16> for u128
impl Shr<u16> for &u128
impl Shr<&u16> for u128
impl Shr<&u16> for &u128
impl Shr<u16> for usize
impl Shr<u16> for &usize
impl Shr<&u16> for usize
impl Shr<&u16> for &usize
impl Shr<u16> for i8
impl Shr<u16> for &i8
impl Shr<&u16> for i8
impl Shr<&u16> for &i8
impl Shr<u16> for i16
impl Shr<u16> for &i16
impl Shr<&u16> for i16
impl Shr<&u16> for &i16
impl Shr<u16> for i32
impl Shr<u16> for &i32
impl Shr<&u16> for i32
impl Shr<&u16> for &i32
impl Shr<u16> for i64
impl Shr<u16> for &i64
impl Shr<&u16> for i64
impl Shr<&u16> for &i64
impl Shr<u16> for i128
impl Shr<u16> for &i128
impl Shr<&u16> for i128
impl Shr<&u16> for &i128
impl Shr<u16> for isize
impl Shr<u16> for &isize
impl Shr<&u16> for isize
impl Shr<&u16> for &isize
impl ShrAssign<u16> for u8
impl ShrAssign<&u16> for u8
impl ShrAssign<u16> for u32
impl ShrAssign<&u16> for u32
impl ShrAssign<u16> for u64
impl ShrAssign<&u16> for u64
impl ShrAssign<u16> for u128
impl ShrAssign<&u16> for u128
impl ShrAssign<u16> for usize
impl ShrAssign<&u16> for usize
impl ShrAssign<u16> for i8
impl ShrAssign<&u16> for i8
impl ShrAssign<u16> for i16
impl ShrAssign<&u16> for i16
impl ShrAssign<u16> for i32
impl ShrAssign<&u16> for i32
impl ShrAssign<u16> for i64
impl ShrAssign<&u16> for i64
impl ShrAssign<u16> for i128
impl ShrAssign<&u16> for i128
impl ShrAssign<u16> for isize
impl ShrAssign<&u16> for isize
impl<'lhs, const N: usize> Shr<u16> for &'lhs Simd<u16, N>
impl<'lhs, const N: usize> Shr<&u16> for &'lhs Simd<u16, N>
```

## `Simd` vectors

```rust
impl<const N: usize> Shr<u16> for Simd<u16, N>
impl<const N: usize> Shr<&u16> for Simd<u16, N>
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1445).
