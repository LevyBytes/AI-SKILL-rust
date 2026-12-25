# `Wrapping`: `BitAnd` impls for every integer type

```rust
impl BitAnd for Wrapping<usize>
impl BitAnd<Wrapping<usize>> for &Wrapping<usize>
impl BitAnd<&Wrapping<usize>> for Wrapping<usize>
impl BitAnd<&Wrapping<usize>> for &Wrapping<usize>
impl BitAnd for Wrapping<u8>
impl BitAnd<Wrapping<u8>> for &Wrapping<u8>
impl BitAnd<&Wrapping<u8>> for Wrapping<u8>
impl BitAnd<&Wrapping<u8>> for &Wrapping<u8>
impl BitAnd for Wrapping<u16>
impl BitAnd<Wrapping<u16>> for &Wrapping<u16>
impl BitAnd<&Wrapping<u16>> for Wrapping<u16>
impl BitAnd<&Wrapping<u16>> for &Wrapping<u16>
impl BitAnd for Wrapping<u32>
impl BitAnd<Wrapping<u32>> for &Wrapping<u32>
impl BitAnd<&Wrapping<u32>> for Wrapping<u32>
impl BitAnd<&Wrapping<u32>> for &Wrapping<u32>
impl BitAnd for Wrapping<u64>
impl BitAnd<Wrapping<u64>> for &Wrapping<u64>
impl BitAnd<&Wrapping<u64>> for Wrapping<u64>
impl BitAnd<&Wrapping<u64>> for &Wrapping<u64>
impl BitAnd for Wrapping<u128>
impl BitAnd<Wrapping<u128>> for &Wrapping<u128>
impl BitAnd<&Wrapping<u128>> for Wrapping<u128>
impl BitAnd<&Wrapping<u128>> for &Wrapping<u128>
impl BitAnd for Wrapping<isize>
impl BitAnd<Wrapping<isize>> for &Wrapping<isize>
impl BitAnd<&Wrapping<isize>> for Wrapping<isize>
impl BitAnd<&Wrapping<isize>> for &Wrapping<isize>
impl BitAnd for Wrapping<i8>
impl BitAnd<Wrapping<i8>> for &Wrapping<i8>
impl BitAnd<&Wrapping<i8>> for Wrapping<i8>
impl BitAnd<&Wrapping<i8>> for &Wrapping<i8>
impl BitAnd for Wrapping<i16>
impl BitAnd<Wrapping<i16>> for &Wrapping<i16>
impl BitAnd<&Wrapping<i16>> for Wrapping<i16>
impl BitAnd<&Wrapping<i16>> for &Wrapping<i16>
impl BitAnd for Wrapping<i32>
impl BitAnd<Wrapping<i32>> for &Wrapping<i32>
impl BitAnd<&Wrapping<i32>> for Wrapping<i32>
impl BitAnd<&Wrapping<i32>> for &Wrapping<i32>
impl BitAnd for Wrapping<i64>
impl BitAnd<Wrapping<i64>> for &Wrapping<i64>
impl BitAnd<&Wrapping<i64>> for Wrapping<i64>
impl BitAnd<&Wrapping<i64>> for &Wrapping<i64>
impl BitAnd for Wrapping<i128>
impl BitAnd<Wrapping<i128>> for &Wrapping<i128>
impl BitAnd<&Wrapping<i128>> for Wrapping<i128>
impl BitAnd<&Wrapping<i128>> for &Wrapping<i128>
```

Source: [`wrapping.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/wrapping.rs#L43).
