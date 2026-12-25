# `Wrapping`: `Add` impls for every integer type

```rust
impl Add for Wrapping<usize>
impl Add<Wrapping<usize>> for &Wrapping<usize>
impl Add<&Wrapping<usize>> for Wrapping<usize>
impl Add<&Wrapping<usize>> for &Wrapping<usize>
impl Add for Wrapping<u8>
impl Add<Wrapping<u8>> for &Wrapping<u8>
impl Add<&Wrapping<u8>> for Wrapping<u8>
impl Add<&Wrapping<u8>> for &Wrapping<u8>
impl Add for Wrapping<u16>
impl Add<Wrapping<u16>> for &Wrapping<u16>
impl Add<&Wrapping<u16>> for Wrapping<u16>
impl Add<&Wrapping<u16>> for &Wrapping<u16>
impl Add for Wrapping<u32>
impl Add<Wrapping<u32>> for &Wrapping<u32>
impl Add<&Wrapping<u32>> for Wrapping<u32>
impl Add<&Wrapping<u32>> for &Wrapping<u32>
impl Add for Wrapping<u64>
impl Add<Wrapping<u64>> for &Wrapping<u64>
impl Add<&Wrapping<u64>> for Wrapping<u64>
impl Add<&Wrapping<u64>> for &Wrapping<u64>
impl Add for Wrapping<u128>
impl Add<Wrapping<u128>> for &Wrapping<u128>
impl Add<&Wrapping<u128>> for Wrapping<u128>
impl Add<&Wrapping<u128>> for &Wrapping<u128>
impl Add for Wrapping<isize>
impl Add<Wrapping<isize>> for &Wrapping<isize>
impl Add<&Wrapping<isize>> for Wrapping<isize>
impl Add<&Wrapping<isize>> for &Wrapping<isize>
impl Add for Wrapping<i8>
impl Add<Wrapping<i8>> for &Wrapping<i8>
impl Add<&Wrapping<i8>> for Wrapping<i8>
impl Add<&Wrapping<i8>> for &Wrapping<i8>
impl Add for Wrapping<i16>
impl Add<Wrapping<i16>> for &Wrapping<i16>
impl Add<&Wrapping<i16>> for Wrapping<i16>
impl Add<&Wrapping<i16>> for &Wrapping<i16>
impl Add for Wrapping<i32>
impl Add<Wrapping<i32>> for &Wrapping<i32>
impl Add<&Wrapping<i32>> for Wrapping<i32>
impl Add<&Wrapping<i32>> for &Wrapping<i32>
impl Add for Wrapping<i64>
impl Add<Wrapping<i64>> for &Wrapping<i64>
impl Add<&Wrapping<i64>> for Wrapping<i64>
impl Add<&Wrapping<i64>> for &Wrapping<i64>
impl Add for Wrapping<i128>
impl Add<Wrapping<i128>> for &Wrapping<i128>
impl Add<&Wrapping<i128>> for Wrapping<i128>
impl Add<&Wrapping<i128>> for &Wrapping<i128>
```

Source: [`wrapping.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/wrapping.rs#L43).
