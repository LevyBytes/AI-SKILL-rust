# `Wrapping`: `Div` impls for every integer type

```rust
impl Div for Wrapping<usize>
impl Div<Wrapping<usize>> for &Wrapping<usize>
impl Div<&Wrapping<usize>> for Wrapping<usize>
impl Div<&Wrapping<usize>> for &Wrapping<usize>
impl Div for Wrapping<u8>
impl Div<Wrapping<u8>> for &Wrapping<u8>
impl Div<&Wrapping<u8>> for Wrapping<u8>
impl Div<&Wrapping<u8>> for &Wrapping<u8>
impl Div for Wrapping<u16>
impl Div<Wrapping<u16>> for &Wrapping<u16>
impl Div<&Wrapping<u16>> for Wrapping<u16>
impl Div<&Wrapping<u16>> for &Wrapping<u16>
impl Div for Wrapping<u32>
impl Div<Wrapping<u32>> for &Wrapping<u32>
impl Div<&Wrapping<u32>> for Wrapping<u32>
impl Div<&Wrapping<u32>> for &Wrapping<u32>
impl Div for Wrapping<u64>
impl Div<Wrapping<u64>> for &Wrapping<u64>
impl Div<&Wrapping<u64>> for Wrapping<u64>
impl Div<&Wrapping<u64>> for &Wrapping<u64>
impl Div for Wrapping<u128>
impl Div<Wrapping<u128>> for &Wrapping<u128>
impl Div<&Wrapping<u128>> for Wrapping<u128>
impl Div<&Wrapping<u128>> for &Wrapping<u128>
impl Div for Wrapping<isize>
impl Div<Wrapping<isize>> for &Wrapping<isize>
impl Div<&Wrapping<isize>> for Wrapping<isize>
impl Div<&Wrapping<isize>> for &Wrapping<isize>
impl Div for Wrapping<i8>
impl Div<Wrapping<i8>> for &Wrapping<i8>
impl Div<&Wrapping<i8>> for Wrapping<i8>
impl Div<&Wrapping<i8>> for &Wrapping<i8>
impl Div for Wrapping<i16>
impl Div<Wrapping<i16>> for &Wrapping<i16>
impl Div<&Wrapping<i16>> for Wrapping<i16>
impl Div<&Wrapping<i16>> for &Wrapping<i16>
impl Div for Wrapping<i32>
impl Div<Wrapping<i32>> for &Wrapping<i32>
impl Div<&Wrapping<i32>> for Wrapping<i32>
impl Div<&Wrapping<i32>> for &Wrapping<i32>
impl Div for Wrapping<i64>
impl Div<Wrapping<i64>> for &Wrapping<i64>
impl Div<&Wrapping<i64>> for Wrapping<i64>
impl Div<&Wrapping<i64>> for &Wrapping<i64>
impl Div for Wrapping<i128>
impl Div<Wrapping<i128>> for &Wrapping<i128>
impl Div<&Wrapping<i128>> for Wrapping<i128>
impl Div<&Wrapping<i128>> for &Wrapping<i128>
```

Source: [`wrapping.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/wrapping.rs#L43).
