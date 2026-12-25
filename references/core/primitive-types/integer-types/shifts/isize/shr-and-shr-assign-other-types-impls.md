# Shifting other integers by an `isize` with `Shr` and `ShrAssign`

## Integer types

```rust
impl Shr<isize> for u8
impl Shr<isize> for &u8
impl Shr<&isize> for u8
impl Shr<&isize> for &u8
impl Shr<isize> for u16
impl Shr<isize> for &u16
impl Shr<&isize> for u16
impl Shr<&isize> for &u16
impl Shr<isize> for u32
impl Shr<isize> for &u32
impl Shr<&isize> for u32
impl Shr<&isize> for &u32
impl Shr<isize> for u64
impl Shr<isize> for &u64
impl Shr<&isize> for u64
impl Shr<&isize> for &u64
impl Shr<isize> for u128
impl Shr<isize> for &u128
impl Shr<&isize> for u128
impl Shr<&isize> for &u128
impl Shr<isize> for usize
impl Shr<isize> for &usize
impl Shr<&isize> for usize
impl Shr<&isize> for &usize
impl Shr<isize> for i8
impl Shr<isize> for &i8
impl Shr<&isize> for i8
impl Shr<&isize> for &i8
impl Shr<isize> for i16
impl Shr<isize> for &i16
impl Shr<&isize> for i16
impl Shr<&isize> for &i16
impl Shr<isize> for i32
impl Shr<isize> for &i32
impl Shr<&isize> for i32
impl Shr<&isize> for &i32
impl Shr<isize> for i64
impl Shr<isize> for &i64
impl Shr<&isize> for i64
impl Shr<&isize> for &i64
impl Shr<isize> for i128
impl Shr<isize> for &i128
impl Shr<&isize> for i128
impl Shr<&isize> for &i128
impl ShrAssign<isize> for u8
impl ShrAssign<&isize> for u8
impl ShrAssign<isize> for u16
impl ShrAssign<&isize> for u16
impl ShrAssign<isize> for u32
impl ShrAssign<&isize> for u32
impl ShrAssign<isize> for u64
impl ShrAssign<&isize> for u64
impl ShrAssign<isize> for u128
impl ShrAssign<&isize> for u128
impl ShrAssign<isize> for usize
impl ShrAssign<&isize> for usize
impl ShrAssign<isize> for i8
impl ShrAssign<&isize> for i8
impl ShrAssign<isize> for i16
impl ShrAssign<&isize> for i16
impl ShrAssign<isize> for i32
impl ShrAssign<&isize> for i32
impl ShrAssign<isize> for i64
impl ShrAssign<&isize> for i64
impl ShrAssign<isize> for i128
impl ShrAssign<&isize> for i128
impl<'lhs, const N: usize> Shr<isize> for &'lhs Simd<isize, N>
impl<'lhs, const N: usize> Shr<&isize> for &'lhs Simd<isize, N>
```

## `Simd` vectors

```rust
impl<const N: usize> Shr<isize> for Simd<isize, N>
impl<const N: usize> Shr<&isize> for Simd<isize, N>
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1475).
