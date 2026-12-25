# WebAssembly SIMD maximum: `i8x16_max` to `f64x2_max`

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `max`

```rust
/// Compares lane-wise signed integers, and returns the maximum of
/// each pair.
#[target_feature(enable = "simd128")]
pub fn i8x16_max(a: v128, b: v128) -> v128;

/// Compares lane-wise unsigned integers, and returns the maximum of
/// each pair.
#[target_feature(enable = "simd128")]
pub fn u8x16_max(a: v128, b: v128) -> v128;

/// Compares lane-wise signed integers, and returns the maximum of
/// each pair.
#[target_feature(enable = "simd128")]
pub fn i16x8_max(a: v128, b: v128) -> v128;

/// Compares lane-wise unsigned integers, and returns the maximum of
/// each pair.
#[target_feature(enable = "simd128")]
pub fn u16x8_max(a: v128, b: v128) -> v128;

/// Compares lane-wise signed integers, and returns the maximum of
/// each pair.
#[target_feature(enable = "simd128")]
pub fn i32x4_max(a: v128, b: v128) -> v128;

/// Compares lane-wise unsigned integers, and returns the maximum of
/// each pair.
#[target_feature(enable = "simd128")]
pub fn u32x4_max(a: v128, b: v128) -> v128;

/// Calculates the lane-wise minimum of two 128-bit vectors interpreted
/// as four 32-bit floating point numbers.
#[target_feature(enable = "simd128")]
pub fn f32x4_max(a: v128, b: v128) -> v128;

/// Calculates the lane-wise maximum of two 128-bit vectors interpreted
/// as two 64-bit floating point numbers.
#[target_feature(enable = "simd128")]
pub fn f64x2_max(a: v128, b: v128) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L2494).
