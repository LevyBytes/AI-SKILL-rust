# WebAssembly SIMD float to integer: `i32x4_trunc_sat_f32x4`, `i32x4_trunc_sat_f64x2_zero` and the `u32x4` forms

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `trunc_sat_f32x4`

```rust
/// Converts a 128-bit vector interpreted as four 32-bit floating point numbers
/// into a 128-bit vector of four 32-bit signed integers.
///
/// NaN is converted to 0 and if it's out of bounds it becomes the nearest
/// representable intger.
#[target_feature(enable = "simd128")]
pub fn i32x4_trunc_sat_f32x4(a: v128) -> v128;

/// Converts a 128-bit vector interpreted as four 32-bit floating point numbers
/// into a 128-bit vector of four 32-bit unsigned integers.
///
/// NaN is converted to 0 and if it's out of bounds it becomes the nearest
/// representable intger.
#[target_feature(enable = "simd128")]
pub fn u32x4_trunc_sat_f32x4(a: v128) -> v128;
```

## `trunc_sat_f64x2_zero`

```rust
/// Saturating conversion of the two double-precision floating point lanes to
/// two lower integer lanes using the IEEE `convertToIntegerTowardZero`
/// function.
///
/// The two higher lanes of the result are initialized to zero. If any input
/// lane is a NaN, the resulting lane is 0. If the rounded integer value of a
/// lane is outside the range of the destination type, the result is saturated
/// to the nearest representable integer value.
#[target_feature(enable = "simd128")]
pub fn i32x4_trunc_sat_f64x2_zero(a: v128) -> v128;

/// Saturating conversion of the two double-precision floating point lanes to
/// two lower integer lanes using the IEEE `convertToIntegerTowardZero`
/// function.
///
/// The two higher lanes of the result are initialized to zero. If any input
/// lane is a NaN, the resulting lane is 0. If the rounded integer value of a
/// lane is outside the range of the destination type, the result is saturated
/// to the nearest representable integer value.
#[target_feature(enable = "simd128")]
pub fn u32x4_trunc_sat_f64x2_zero(a: v128) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L4122).
