# `Wrapping`: `Not` and `Neg` impls

## `Neg`

```rust
impl Neg for Wrapping<usize>
impl Neg for &Wrapping<usize>
impl Neg for Wrapping<u8>
impl Neg for &Wrapping<u8>
impl Neg for Wrapping<u16>
impl Neg for &Wrapping<u16>
impl Neg for Wrapping<u32>
impl Neg for &Wrapping<u32>
impl Neg for Wrapping<u64>
impl Neg for &Wrapping<u64>
impl Neg for Wrapping<u128>
impl Neg for &Wrapping<u128>
impl Neg for Wrapping<isize>
impl Neg for &Wrapping<isize>
impl Neg for Wrapping<i8>
impl Neg for &Wrapping<i8>
impl Neg for Wrapping<i16>
impl Neg for &Wrapping<i16>
impl Neg for Wrapping<i32>
impl Neg for &Wrapping<i32>
impl Neg for Wrapping<i64>
impl Neg for &Wrapping<i64>
impl Neg for Wrapping<i128>
impl Neg for &Wrapping<i128>
```

## `Not`

```rust
impl Not for Wrapping<usize>
impl Not for &Wrapping<usize>
impl Not for Wrapping<u8>
impl Not for &Wrapping<u8>
impl Not for Wrapping<u16>
impl Not for &Wrapping<u16>
impl Not for Wrapping<u32>
impl Not for &Wrapping<u32>
impl Not for Wrapping<u64>
impl Not for &Wrapping<u64>
impl Not for Wrapping<u128>
impl Not for &Wrapping<u128>
impl Not for Wrapping<isize>
impl Not for &Wrapping<isize>
impl Not for Wrapping<i8>
impl Not for &Wrapping<i8>
impl Not for Wrapping<i16>
impl Not for &Wrapping<i16>
impl Not for Wrapping<i32>
impl Not for &Wrapping<i32>
impl Not for Wrapping<i64>
impl Not for &Wrapping<i64>
impl Not for Wrapping<i128>
impl Not for &Wrapping<i128>
```

Source: [`wrapping.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/wrapping.rs#L43).
