# `Wrapping`: `BitXor` impls for every integer type

```rust
impl BitXor for Wrapping<usize>
impl BitXor<Wrapping<usize>> for &Wrapping<usize>
impl BitXor<&Wrapping<usize>> for Wrapping<usize>
impl BitXor<&Wrapping<usize>> for &Wrapping<usize>
impl BitXor for Wrapping<u8>
impl BitXor<Wrapping<u8>> for &Wrapping<u8>
impl BitXor<&Wrapping<u8>> for Wrapping<u8>
impl BitXor<&Wrapping<u8>> for &Wrapping<u8>
impl BitXor for Wrapping<u16>
impl BitXor<Wrapping<u16>> for &Wrapping<u16>
impl BitXor<&Wrapping<u16>> for Wrapping<u16>
impl BitXor<&Wrapping<u16>> for &Wrapping<u16>
impl BitXor for Wrapping<u32>
impl BitXor<Wrapping<u32>> for &Wrapping<u32>
impl BitXor<&Wrapping<u32>> for Wrapping<u32>
impl BitXor<&Wrapping<u32>> for &Wrapping<u32>
impl BitXor for Wrapping<u64>
impl BitXor<Wrapping<u64>> for &Wrapping<u64>
impl BitXor<&Wrapping<u64>> for Wrapping<u64>
impl BitXor<&Wrapping<u64>> for &Wrapping<u64>
impl BitXor for Wrapping<u128>
impl BitXor<Wrapping<u128>> for &Wrapping<u128>
impl BitXor<&Wrapping<u128>> for Wrapping<u128>
impl BitXor<&Wrapping<u128>> for &Wrapping<u128>
impl BitXor for Wrapping<isize>
impl BitXor<Wrapping<isize>> for &Wrapping<isize>
impl BitXor<&Wrapping<isize>> for Wrapping<isize>
impl BitXor<&Wrapping<isize>> for &Wrapping<isize>
impl BitXor for Wrapping<i8>
impl BitXor<Wrapping<i8>> for &Wrapping<i8>
impl BitXor<&Wrapping<i8>> for Wrapping<i8>
impl BitXor<&Wrapping<i8>> for &Wrapping<i8>
impl BitXor for Wrapping<i16>
impl BitXor<Wrapping<i16>> for &Wrapping<i16>
impl BitXor<&Wrapping<i16>> for Wrapping<i16>
impl BitXor<&Wrapping<i16>> for &Wrapping<i16>
impl BitXor for Wrapping<i32>
impl BitXor<Wrapping<i32>> for &Wrapping<i32>
impl BitXor<&Wrapping<i32>> for Wrapping<i32>
impl BitXor<&Wrapping<i32>> for &Wrapping<i32>
impl BitXor for Wrapping<i64>
impl BitXor<Wrapping<i64>> for &Wrapping<i64>
impl BitXor<&Wrapping<i64>> for Wrapping<i64>
impl BitXor<&Wrapping<i64>> for &Wrapping<i64>
impl BitXor for Wrapping<i128>
impl BitXor<Wrapping<i128>> for &Wrapping<i128>
impl BitXor<&Wrapping<i128>> for Wrapping<i128>
impl BitXor<&Wrapping<i128>> for &Wrapping<i128>
```

Source: [`wrapping.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/wrapping.rs#L43).
