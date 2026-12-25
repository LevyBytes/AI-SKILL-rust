# `Wrapping`: `Sub` impls for every integer type

```rust
impl Sub for Wrapping<usize>
impl Sub<Wrapping<usize>> for &Wrapping<usize>
impl Sub<&Wrapping<usize>> for Wrapping<usize>
impl Sub<&Wrapping<usize>> for &Wrapping<usize>
impl Sub for Wrapping<u8>
impl Sub<Wrapping<u8>> for &Wrapping<u8>
impl Sub<&Wrapping<u8>> for Wrapping<u8>
impl Sub<&Wrapping<u8>> for &Wrapping<u8>
impl Sub for Wrapping<u16>
impl Sub<Wrapping<u16>> for &Wrapping<u16>
impl Sub<&Wrapping<u16>> for Wrapping<u16>
impl Sub<&Wrapping<u16>> for &Wrapping<u16>
impl Sub for Wrapping<u32>
impl Sub<Wrapping<u32>> for &Wrapping<u32>
impl Sub<&Wrapping<u32>> for Wrapping<u32>
impl Sub<&Wrapping<u32>> for &Wrapping<u32>
impl Sub for Wrapping<u64>
impl Sub<Wrapping<u64>> for &Wrapping<u64>
impl Sub<&Wrapping<u64>> for Wrapping<u64>
impl Sub<&Wrapping<u64>> for &Wrapping<u64>
impl Sub for Wrapping<u128>
impl Sub<Wrapping<u128>> for &Wrapping<u128>
impl Sub<&Wrapping<u128>> for Wrapping<u128>
impl Sub<&Wrapping<u128>> for &Wrapping<u128>
impl Sub for Wrapping<isize>
impl Sub<Wrapping<isize>> for &Wrapping<isize>
impl Sub<&Wrapping<isize>> for Wrapping<isize>
impl Sub<&Wrapping<isize>> for &Wrapping<isize>
impl Sub for Wrapping<i8>
impl Sub<Wrapping<i8>> for &Wrapping<i8>
impl Sub<&Wrapping<i8>> for Wrapping<i8>
impl Sub<&Wrapping<i8>> for &Wrapping<i8>
impl Sub for Wrapping<i16>
impl Sub<Wrapping<i16>> for &Wrapping<i16>
impl Sub<&Wrapping<i16>> for Wrapping<i16>
impl Sub<&Wrapping<i16>> for &Wrapping<i16>
impl Sub for Wrapping<i32>
impl Sub<Wrapping<i32>> for &Wrapping<i32>
impl Sub<&Wrapping<i32>> for Wrapping<i32>
impl Sub<&Wrapping<i32>> for &Wrapping<i32>
impl Sub for Wrapping<i64>
impl Sub<Wrapping<i64>> for &Wrapping<i64>
impl Sub<&Wrapping<i64>> for Wrapping<i64>
impl Sub<&Wrapping<i64>> for &Wrapping<i64>
impl Sub for Wrapping<i128>
impl Sub<Wrapping<i128>> for &Wrapping<i128>
impl Sub<&Wrapping<i128>> for Wrapping<i128>
impl Sub<&Wrapping<i128>> for &Wrapping<i128>
```

Source: [`wrapping.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/wrapping.rs#L43).
