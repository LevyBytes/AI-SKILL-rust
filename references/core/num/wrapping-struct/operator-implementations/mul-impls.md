# `Wrapping`: `Mul` impls for every integer type

```rust
impl Mul for Wrapping<usize>
impl Mul<Wrapping<usize>> for &Wrapping<usize>
impl Mul<&Wrapping<usize>> for Wrapping<usize>
impl Mul<&Wrapping<usize>> for &Wrapping<usize>
impl Mul for Wrapping<u8>
impl Mul<Wrapping<u8>> for &Wrapping<u8>
impl Mul<&Wrapping<u8>> for Wrapping<u8>
impl Mul<&Wrapping<u8>> for &Wrapping<u8>
impl Mul for Wrapping<u16>
impl Mul<Wrapping<u16>> for &Wrapping<u16>
impl Mul<&Wrapping<u16>> for Wrapping<u16>
impl Mul<&Wrapping<u16>> for &Wrapping<u16>
impl Mul for Wrapping<u32>
impl Mul<Wrapping<u32>> for &Wrapping<u32>
impl Mul<&Wrapping<u32>> for Wrapping<u32>
impl Mul<&Wrapping<u32>> for &Wrapping<u32>
impl Mul for Wrapping<u64>
impl Mul<Wrapping<u64>> for &Wrapping<u64>
impl Mul<&Wrapping<u64>> for Wrapping<u64>
impl Mul<&Wrapping<u64>> for &Wrapping<u64>
impl Mul for Wrapping<u128>
impl Mul<Wrapping<u128>> for &Wrapping<u128>
impl Mul<&Wrapping<u128>> for Wrapping<u128>
impl Mul<&Wrapping<u128>> for &Wrapping<u128>
impl Mul for Wrapping<isize>
impl Mul<Wrapping<isize>> for &Wrapping<isize>
impl Mul<&Wrapping<isize>> for Wrapping<isize>
impl Mul<&Wrapping<isize>> for &Wrapping<isize>
impl Mul for Wrapping<i8>
impl Mul<Wrapping<i8>> for &Wrapping<i8>
impl Mul<&Wrapping<i8>> for Wrapping<i8>
impl Mul<&Wrapping<i8>> for &Wrapping<i8>
impl Mul for Wrapping<i16>
impl Mul<Wrapping<i16>> for &Wrapping<i16>
impl Mul<&Wrapping<i16>> for Wrapping<i16>
impl Mul<&Wrapping<i16>> for &Wrapping<i16>
impl Mul for Wrapping<i32>
impl Mul<Wrapping<i32>> for &Wrapping<i32>
impl Mul<&Wrapping<i32>> for Wrapping<i32>
impl Mul<&Wrapping<i32>> for &Wrapping<i32>
impl Mul for Wrapping<i64>
impl Mul<Wrapping<i64>> for &Wrapping<i64>
impl Mul<&Wrapping<i64>> for Wrapping<i64>
impl Mul<&Wrapping<i64>> for &Wrapping<i64>
impl Mul for Wrapping<i128>
impl Mul<Wrapping<i128>> for &Wrapping<i128>
impl Mul<&Wrapping<i128>> for Wrapping<i128>
impl Mul<&Wrapping<i128>> for &Wrapping<i128>
```

Source: [`wrapping.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/wrapping.rs#L43).
