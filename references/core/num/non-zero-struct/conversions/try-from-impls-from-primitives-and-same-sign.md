# `NonZero`: list of `TryFrom` impls from primitive integers, between types of the same signedness, and from `u8`, `u16` and `u32` to `i8` and `i16`

```rust
impl TryFrom<NonZero<usize>> for Alignment
impl TryFrom<u8> for NonZero<u8>
impl TryFrom<u16> for NonZero<u16>
impl TryFrom<u32> for NonZero<u32>
impl TryFrom<u64> for NonZero<u64>
impl TryFrom<u128> for NonZero<u128>
impl TryFrom<usize> for NonZero<usize>
impl TryFrom<i8> for NonZero<i8>
impl TryFrom<i16> for NonZero<i16>
impl TryFrom<i32> for NonZero<i32>
impl TryFrom<i64> for NonZero<i64>
impl TryFrom<i128> for NonZero<i128>
impl TryFrom<isize> for NonZero<isize>
impl TryFrom<NonZero<u16>> for NonZero<u8>
impl TryFrom<NonZero<u32>> for NonZero<u8>
impl TryFrom<NonZero<u32>> for NonZero<u16>
impl TryFrom<NonZero<u32>> for NonZero<usize>
impl TryFrom<NonZero<u64>> for NonZero<u8>
impl TryFrom<NonZero<u64>> for NonZero<u16>
impl TryFrom<NonZero<u64>> for NonZero<u32>
impl TryFrom<NonZero<u64>> for NonZero<usize>
impl TryFrom<NonZero<u128>> for NonZero<u8>
impl TryFrom<NonZero<u128>> for NonZero<u16>
impl TryFrom<NonZero<u128>> for NonZero<u32>
impl TryFrom<NonZero<u128>> for NonZero<u64>
impl TryFrom<NonZero<u128>> for NonZero<usize>
impl TryFrom<NonZero<usize>> for NonZero<u8>
impl TryFrom<NonZero<usize>> for NonZero<u16>
impl TryFrom<NonZero<usize>> for NonZero<u32>
impl TryFrom<NonZero<usize>> for NonZero<u64>
impl TryFrom<NonZero<usize>> for NonZero<u128>
impl TryFrom<NonZero<i16>> for NonZero<i8>
impl TryFrom<NonZero<i32>> for NonZero<i8>
impl TryFrom<NonZero<i32>> for NonZero<i16>
impl TryFrom<NonZero<i32>> for NonZero<isize>
impl TryFrom<NonZero<i64>> for NonZero<i8>
impl TryFrom<NonZero<i64>> for NonZero<i16>
impl TryFrom<NonZero<i64>> for NonZero<i32>
impl TryFrom<NonZero<i64>> for NonZero<isize>
impl TryFrom<NonZero<i128>> for NonZero<i8>
impl TryFrom<NonZero<i128>> for NonZero<i16>
impl TryFrom<NonZero<i128>> for NonZero<i32>
impl TryFrom<NonZero<i128>> for NonZero<i64>
impl TryFrom<NonZero<i128>> for NonZero<isize>
impl TryFrom<NonZero<isize>> for NonZero<i8>
impl TryFrom<NonZero<isize>> for NonZero<i16>
impl TryFrom<NonZero<isize>> for NonZero<i32>
impl TryFrom<NonZero<isize>> for NonZero<i64>
impl TryFrom<NonZero<isize>> for NonZero<i128>
impl TryFrom<NonZero<u8>> for NonZero<i8>
impl TryFrom<NonZero<u16>> for NonZero<i8>
impl TryFrom<NonZero<u16>> for NonZero<i16>
impl TryFrom<NonZero<u16>> for NonZero<isize>
impl TryFrom<NonZero<u32>> for NonZero<i8>
impl TryFrom<NonZero<u32>> for NonZero<i16>
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L112).
