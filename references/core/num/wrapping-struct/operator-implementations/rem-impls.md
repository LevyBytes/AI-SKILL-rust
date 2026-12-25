# `Wrapping`: `Rem` impls for every integer type

```rust
impl Rem for Wrapping<usize>
impl Rem<Wrapping<usize>> for &Wrapping<usize>
impl Rem<&Wrapping<usize>> for Wrapping<usize>
impl Rem<&Wrapping<usize>> for &Wrapping<usize>
impl Rem for Wrapping<u8>
impl Rem<Wrapping<u8>> for &Wrapping<u8>
impl Rem<&Wrapping<u8>> for Wrapping<u8>
impl Rem<&Wrapping<u8>> for &Wrapping<u8>
impl Rem for Wrapping<u16>
impl Rem<Wrapping<u16>> for &Wrapping<u16>
impl Rem<&Wrapping<u16>> for Wrapping<u16>
impl Rem<&Wrapping<u16>> for &Wrapping<u16>
impl Rem for Wrapping<u32>
impl Rem<Wrapping<u32>> for &Wrapping<u32>
impl Rem<&Wrapping<u32>> for Wrapping<u32>
impl Rem<&Wrapping<u32>> for &Wrapping<u32>
impl Rem for Wrapping<u64>
impl Rem<Wrapping<u64>> for &Wrapping<u64>
impl Rem<&Wrapping<u64>> for Wrapping<u64>
impl Rem<&Wrapping<u64>> for &Wrapping<u64>
impl Rem for Wrapping<u128>
impl Rem<Wrapping<u128>> for &Wrapping<u128>
impl Rem<&Wrapping<u128>> for Wrapping<u128>
impl Rem<&Wrapping<u128>> for &Wrapping<u128>
impl Rem for Wrapping<isize>
impl Rem<Wrapping<isize>> for &Wrapping<isize>
impl Rem<&Wrapping<isize>> for Wrapping<isize>
impl Rem<&Wrapping<isize>> for &Wrapping<isize>
impl Rem for Wrapping<i8>
impl Rem<Wrapping<i8>> for &Wrapping<i8>
impl Rem<&Wrapping<i8>> for Wrapping<i8>
impl Rem<&Wrapping<i8>> for &Wrapping<i8>
impl Rem for Wrapping<i16>
impl Rem<Wrapping<i16>> for &Wrapping<i16>
impl Rem<&Wrapping<i16>> for Wrapping<i16>
impl Rem<&Wrapping<i16>> for &Wrapping<i16>
impl Rem for Wrapping<i32>
impl Rem<Wrapping<i32>> for &Wrapping<i32>
impl Rem<&Wrapping<i32>> for Wrapping<i32>
impl Rem<&Wrapping<i32>> for &Wrapping<i32>
impl Rem for Wrapping<i64>
impl Rem<Wrapping<i64>> for &Wrapping<i64>
impl Rem<&Wrapping<i64>> for Wrapping<i64>
impl Rem<&Wrapping<i64>> for &Wrapping<i64>
impl Rem for Wrapping<i128>
impl Rem<Wrapping<i128>> for &Wrapping<i128>
impl Rem<&Wrapping<i128>> for Wrapping<i128>
impl Rem<&Wrapping<i128>> for &Wrapping<i128>
```

Source: [`wrapping.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/wrapping.rs#L43).
