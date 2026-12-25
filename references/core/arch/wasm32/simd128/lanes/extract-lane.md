# WebAssembly SIMD lane extraction: `i8x16_extract_lane` to `f64x2_extract_lane`

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `extract_lane`

```rust
/// Extracts a lane from a 128-bit vector interpreted as 16 packed i8 numbers.
///
/// Extracts the scalar value of lane specified in the immediate mode operand
/// `N` from `a`. If `N` is out of bounds then it is a compile time error.
#[target_feature(enable = "simd128")]
pub fn i8x16_extract_lane<const N: usize>(a: v128) -> i8;

/// Extracts a lane from a 128-bit vector interpreted as 16 packed u8 numbers.
///
/// Extracts the scalar value of lane specified in the immediate mode operand
/// `N` from `a`. If `N` is out of bounds then it is a compile time error.
#[target_feature(enable = "simd128")]
pub fn u8x16_extract_lane<const N: usize>(a: v128) -> u8;

/// Extracts a lane from a 128-bit vector interpreted as 8 packed i16 numbers.
///
/// Extracts a the scalar value of lane specified in the immediate mode operand
/// `N` from `a`. If `N` is out of bounds then it is a compile time error.
#[target_feature(enable = "simd128")]
pub fn i16x8_extract_lane<const N: usize>(a: v128) -> i16;

/// Extracts a lane from a 128-bit vector interpreted as 8 packed u16 numbers.
///
/// Extracts a the scalar value of lane specified in the immediate mode operand
/// `N` from `a`. If `N` is out of bounds then it is a compile time error.
#[target_feature(enable = "simd128")]
pub fn u16x8_extract_lane<const N: usize>(a: v128) -> u16;

/// Extracts a lane from a 128-bit vector interpreted as 4 packed i32 numbers.
///
/// Extracts the scalar value of lane specified in the immediate mode operand
/// `N` from `a`. If `N` is out of bounds then it is a compile time error.
#[target_feature(enable = "simd128")]
pub fn i32x4_extract_lane<const N: usize>(a: v128) -> i32;
```

```rust
/// Extracts a lane from a 128-bit vector interpreted as 4 packed u32 numbers.
///
/// Extracts the scalar value of lane specified in the immediate mode operand
/// `N` from `a`. If `N` is out of bounds then it is a compile time error.
#[target_feature(enable = "simd128")]
pub fn u32x4_extract_lane<const N: usize>(a: v128) -> u32;

/// Extracts a lane from a 128-bit vector interpreted as 2 packed i64 numbers.
///
/// Extracts the scalar value of lane specified in the immediate mode operand
/// `N` from `a`. If `N` is out of bounds then it is a compile time error.
#[target_feature(enable = "simd128")]
pub fn i64x2_extract_lane<const N: usize>(a: v128) -> i64;

/// Extracts a lane from a 128-bit vector interpreted as 2 packed u64 numbers.
///
/// Extracts the scalar value of lane specified in the immediate mode operand
/// `N` from `a`. If `N` is out of bounds then it is a compile time error.
#[target_feature(enable = "simd128")]
pub fn u64x2_extract_lane<const N: usize>(a: v128) -> u64;

/// Extracts a lane from a 128-bit vector interpreted as 4 packed f32 numbers.
///
/// Extracts the scalar value of lane specified fn the immediate mode operand
/// `N` from `a`. If `N` is out of bounds then it is a compile time error.
#[target_feature(enable = "simd128")]
pub fn f32x4_extract_lane<const N: usize>(a: v128) -> f32;

/// Extracts a lane from a 128-bit vector interpreted as 2 packed f64 numbers.
///
/// Extracts the scalar value of lane specified fn the immediate mode operand
/// `N` from `a`. If `N` fs out of bounds then it is a compile time error.
#[target_feature(enable = "simd128")]
pub fn f64x2_extract_lane<const N: usize>(a: v128) -> f64;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L1030).
