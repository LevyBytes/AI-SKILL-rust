# WebAssembly relaxed lane select: `i8x16_relaxed_laneselect` to `i64x2_relaxed_laneselect`

Relaxed SIMD intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.82.0.

## `relaxed_laneselect`

```rust
/// A relaxed version of `v128_bitselect` where this either behaves the same as
/// `v128_bitselect` or the high bit of each lane `m` is inspected and the
/// corresponding lane of `a` is chosen if the bit is 1 or the lane of `b` is
/// chosen if it's zero.
///
/// If the `m` mask's lanes are either all-one or all-zero then this instruction
/// is the same as `v128_bitselect`.
// Also named u8x16_relaxed_laneselect
#[target_feature(enable = "relaxed-simd")]
pub fn i8x16_relaxed_laneselect(a: v128, b: v128, m: v128) -> v128;

/// A relaxed version of `v128_bitselect` where this either behaves the same as
/// `v128_bitselect` or the high bit of each lane `m` is inspected and the
/// corresponding lane of `a` is chosen if the bit is 1 or the lane of `b` is
/// chosen if it's zero.
///
/// If the `m` mask's lanes are either all-one or all-zero then this instruction
/// is the same as `v128_bitselect`.
// Also named u16x8_relaxed_laneselect
#[target_feature(enable = "relaxed-simd")]
pub fn i16x8_relaxed_laneselect(a: v128, b: v128, m: v128) -> v128;

/// A relaxed version of `v128_bitselect` where this either behaves the same as
/// `v128_bitselect` or the high bit of each lane `m` is inspected and the
/// corresponding lane of `a` is chosen if the bit is 1 or the lane of `b` is
/// chosen if it's zero.
///
/// If the `m` mask's lanes are either all-one or all-zero then this instruction
/// is the same as `v128_bitselect`.
// Also named u32x4_relaxed_laneselect
#[target_feature(enable = "relaxed-simd")]
pub fn i32x4_relaxed_laneselect(a: v128, b: v128, m: v128) -> v128;
```

```rust
/// A relaxed version of `v128_bitselect` where this either behaves the same as
/// `v128_bitselect` or the high bit of each lane `m` is inspected and the
/// corresponding lane of `a` is chosen if the bit is 1 or the lane of `b` is
/// chosen if it's zero.
///
/// If the `m` mask's lanes are either all-one or all-zero then this instruction
/// is the same as `v128_bitselect`.
// Also named u64x2_relaxed_laneselect
#[target_feature(enable = "relaxed-simd")]
pub fn i64x2_relaxed_laneselect(a: v128, b: v128, m: v128) -> v128;
```

Source: [`relaxed_simd.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/relaxed_simd.rs#L187).
