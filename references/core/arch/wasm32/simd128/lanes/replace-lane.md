# WebAssembly SIMD lane replacement: `i8x16_replace_lane` to `f64x2_replace_lane`

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `replace_lane`

```rust
/// Replaces a lane from a 128-bit vector interpreted as 16 packed i8 numbers.
///
/// Replaces the scalar value of lane specified in the immediate mode operand
/// `N` from `a`. If `N` is out of bounds then it is a compile time error.
#[target_feature(enable = "simd128")]
pub fn i8x16_replace_lane<const N: usize>(a: v128, val: i8) -> v128;

/// Replaces a lane from a 128-bit vector interpreted as 16 packed u8 numbers.
///
/// Replaces the scalar value of lane specified in the immediate mode operand
/// `N` from `a`. If `N` is out of bounds then it is a compile time error.
#[target_feature(enable = "simd128")]
pub fn u8x16_replace_lane<const N: usize>(a: v128, val: u8) -> v128;

/// Replaces a lane from a 128-bit vector interpreted as 8 packed i16 numbers.
///
/// Replaces the scalar value of lane specified in the immediate mode operand
/// `N` from `a`. If `N` is out of bounds then it is a compile time error.
#[target_feature(enable = "simd128")]
pub fn i16x8_replace_lane<const N: usize>(a: v128, val: i16) -> v128;

/// Replaces a lane from a 128-bit vector interpreted as 8 packed u16 numbers.
///
/// Replaces the scalar value of lane specified in the immediate mode operand
/// `N` from `a`. If `N` is out of bounds then it is a compile time error.
#[target_feature(enable = "simd128")]
pub fn u16x8_replace_lane<const N: usize>(a: v128, val: u16) -> v128;

/// Replaces a lane from a 128-bit vector interpreted as 4 packed i32 numbers.
///
/// Replaces the scalar value of lane specified in the immediate mode operand
/// `N` from `a`. If `N` is out of bounds then it is a compile time error.
#[target_feature(enable = "simd128")]
pub fn i32x4_replace_lane<const N: usize>(a: v128, val: i32) -> v128;
```

```rust
/// Replaces a lane from a 128-bit vector interpreted as 4 packed u32 numbers.
///
/// Replaces the scalar value of lane specified in the immediate mode operand
/// `N` from `a`. If `N` is out of bounds then it is a compile time error.
#[target_feature(enable = "simd128")]
pub fn u32x4_replace_lane<const N: usize>(a: v128, val: u32) -> v128;

/// Replaces a lane from a 128-bit vector interpreted as 2 packed i64 numbers.
///
/// Replaces the scalar value of lane specified in the immediate mode operand
/// `N` from `a`. If `N` is out of bounds then it is a compile time error.
#[target_feature(enable = "simd128")]
pub fn i64x2_replace_lane<const N: usize>(a: v128, val: i64) -> v128;

/// Replaces a lane from a 128-bit vector interpreted as 2 packed u64 numbers.
///
/// Replaces the scalar value of lane specified in the immediate mode operand
/// `N` from `a`. If `N` is out of bounds then it is a compile time error.
#[target_feature(enable = "simd128")]
pub fn u64x2_replace_lane<const N: usize>(a: v128, val: u64) -> v128;

/// Replaces a lane from a 128-bit vector interpreted as 4 packed f32 numbers.
///
/// Replaces the scalar value of lane specified fn the immediate mode operand
/// `N` from `a`. If `N` is out of bounds then it is a compile time error.
#[target_feature(enable = "simd128")]
pub fn f32x4_replace_lane<const N: usize>(a: v128, val: f32) -> v128;

/// Replaces a lane from a 128-bit vector interpreted as 2 packed f64 numbers.
///
/// Replaces the scalar value of lane specified in the immediate mode operand
/// `N` from `a`. If `N` is out of bounds then it is a compile time error.
#[target_feature(enable = "simd128")]
pub fn f64x2_replace_lane<const N: usize>(a: v128, val: f64) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L1058).
