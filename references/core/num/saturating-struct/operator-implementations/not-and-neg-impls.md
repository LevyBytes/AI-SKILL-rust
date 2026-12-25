# `Saturating`: `Not` and `Neg` impls

## `Neg`

```rust
impl Neg for Saturating<isize>
impl Neg for &Saturating<isize>
impl Neg for Saturating<i8>
impl Neg for &Saturating<i8>
impl Neg for Saturating<i16>
impl Neg for &Saturating<i16>
impl Neg for Saturating<i32>
impl Neg for &Saturating<i32>
impl Neg for Saturating<i64>
impl Neg for &Saturating<i64>
impl Neg for Saturating<i128>
impl Neg for &Saturating<i128>
```

## `Not`

```rust
impl Not for Saturating<usize>
impl Not for &Saturating<usize>
impl Not for Saturating<u8>
impl Not for &Saturating<u8>
impl Not for Saturating<u16>
impl Not for &Saturating<u16>
impl Not for Saturating<u32>
impl Not for &Saturating<u32>
impl Not for Saturating<u64>
impl Not for &Saturating<u64>
impl Not for Saturating<u128>
impl Not for &Saturating<u128>
impl Not for Saturating<isize>
impl Not for &Saturating<isize>
impl Not for Saturating<i8>
impl Not for &Saturating<i8>
impl Not for Saturating<i16>
impl Not for &Saturating<i16>
impl Not for Saturating<i32>
impl Not for &Saturating<i32>
impl Not for Saturating<i64>
impl Not for &Saturating<i64>
impl Not for Saturating<i128>
impl Not for &Saturating<i128>
```

Source: [`saturating.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/saturating.rs#L38).
