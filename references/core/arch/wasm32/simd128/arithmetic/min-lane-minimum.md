# WebAssembly SIMD minimum: `i8x16_min` to `f64x2_min`

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `min`

```rust
/// Compares lane-wise signed integers, and returns the minimum of
/// each pair.
#[target_feature(enable = "simd128")]
pub fn i8x16_min(a: v128, b: v128) -> v128;

/// Compares lane-wise unsigned integers, and returns the minimum of
/// each pair.
#[target_feature(enable = "simd128")]
pub fn u8x16_min(a: v128, b: v128) -> v128;

/// Compares lane-wise signed integers, and returns the minimum of
/// each pair.
#[target_feature(enable = "simd128")]
pub fn i16x8_min(a: v128, b: v128) -> v128;

/// Compares lane-wise unsigned integers, and returns the minimum of
/// each pair.
#[target_feature(enable = "simd128")]
pub fn u16x8_min(a: v128, b: v128) -> v128;

/// Compares lane-wise signed integers, and returns the minimum of
/// each pair.
#[target_feature(enable = "simd128")]
pub fn i32x4_min(a: v128, b: v128) -> v128;

/// Compares lane-wise unsigned integers, and returns the minimum of
/// each pair.
#[target_feature(enable = "simd128")]
pub fn u32x4_min(a: v128, b: v128) -> v128;

/// Calculates the lane-wise minimum of two 128-bit vectors interpreted
/// as four 32-bit floating point numbers.
#[target_feature(enable = "simd128")]
pub fn f32x4_min(a: v128, b: v128) -> v128;

/// Calculates the lane-wise minimum of two 128-bit vectors interpreted
/// as two 64-bit floating point numbers.
#[target_feature(enable = "simd128")]
pub fn f64x2_min(a: v128, b: v128) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L2468).
