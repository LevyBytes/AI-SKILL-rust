# WebAssembly SIMD shift left: `i8x16_shl` to `i64x2_shl`

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `shl`

```rust
/// Shifts each lane to the left by the specified number of bits.
///
/// Only the low bits of the shift amount are used if the shift amount is
/// greater than the lane width.
// Also named u8x16_shl
#[target_feature(enable = "simd128")]
pub fn i8x16_shl(a: v128, amt: u32) -> v128;

/// Shifts each lane to the left by the specified number of bits.
///
/// Only the low bits of the shift amount are used if the shift amount is
/// greater than the lane width.
// Also named u16x8_shl
#[target_feature(enable = "simd128")]
pub fn i16x8_shl(a: v128, amt: u32) -> v128;

/// Shifts each lane to the left by the specified number of bits.
///
/// Only the low bits of the shift amount are used if the shift amount is
/// greater than the lane width.
// Also named u32x4_shl
#[target_feature(enable = "simd128")]
pub fn i32x4_shl(a: v128, amt: u32) -> v128;

/// Shifts each lane to the left by the specified number of bits.
///
/// Only the low bits of the shift amount are used if the shift amount is
/// greater than the lane width.
// Also named u64x2_shl
#[target_feature(enable = "simd128")]
pub fn i64x2_shl(a: v128, amt: u32) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L2334).
