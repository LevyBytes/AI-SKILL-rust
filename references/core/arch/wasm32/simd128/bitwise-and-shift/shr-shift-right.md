# WebAssembly SIMD shift right: `i8x16_shr` to `u64x2_shr`

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `shr`

```rust
/// Shifts each lane to the right by the specified number of bits, sign
/// extending.
///
/// Only the low bits of the shift amount are used if the shift amount is
/// greater than the lane width.
#[target_feature(enable = "simd128")]
pub fn i8x16_shr(a: v128, amt: u32) -> v128;

/// Shifts each lane to the right by the specified number of bits, shifting in
/// zeros.
///
/// Only the low bits of the shift amount are used if the shift amount is
/// greater than the lane width.
#[target_feature(enable = "simd128")]
pub fn u8x16_shr(a: v128, amt: u32) -> v128;

/// Shifts each lane to the right by the specified number of bits, sign
/// extending.
///
/// Only the low bits of the shift amount are used if the shift amount is
/// greater than the lane width.
#[target_feature(enable = "simd128")]
pub fn i16x8_shr(a: v128, amt: u32) -> v128;

/// Shifts each lane to the right by the specified number of bits, shifting in
/// zeros.
///
/// Only the low bits of the shift amount are used if the shift amount is
/// greater than the lane width.
#[target_feature(enable = "simd128")]
pub fn u16x8_shr(a: v128, amt: u32) -> v128;

/// Shifts each lane to the right by the specified number of bits, sign
/// extending.
///
/// Only the low bits of the shift amount are used if the shift amount is
/// greater than the lane width.
#[target_feature(enable = "simd128")]
pub fn i32x4_shr(a: v128, amt: u32) -> v128;
```

```rust
/// Shifts each lane to the right by the specified number of bits, shifting in
/// zeros.
///
/// Only the low bits of the shift amount are used if the shift amount is
/// greater than the lane width.
#[target_feature(enable = "simd128")]
pub fn u32x4_shr(a: v128, amt: u32) -> v128;

/// Shifts each lane to the right by the specified number of bits, sign
/// extending.
///
/// Only the low bits of the shift amount are used if the shift amount is
/// greater than the lane width.
#[target_feature(enable = "simd128")]
pub fn i64x2_shr(a: v128, amt: u32) -> v128;

/// Shifts each lane to the right by the specified number of bits, shifting in
/// zeros.
///
/// Only the low bits of the shift amount are used if the shift amount is
/// greater than the lane width.
#[target_feature(enable = "simd128")]
pub fn u64x2_shr(a: v128, amt: u32) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L2369).
