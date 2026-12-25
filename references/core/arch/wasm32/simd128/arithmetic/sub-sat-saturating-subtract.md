# WebAssembly SIMD saturating subtract: `i8x16_sub_sat` to `u16x8_sub_sat`

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `sub_sat`

```rust
/// Subtracts two 128-bit vectors as if they were two packed sixteen 8-bit
/// signed integers, saturating on overflow to `i8::MIN`.
#[target_feature(enable = "simd128")]
pub fn i8x16_sub_sat(a: v128, b: v128) -> v128;

/// Subtracts two 128-bit vectors as if they were two packed sixteen 8-bit
/// unsigned integers, saturating on overflow to 0.
#[target_feature(enable = "simd128")]
pub fn u8x16_sub_sat(a: v128, b: v128) -> v128;

/// Subtracts two 128-bit vectors as if they were two packed eight 16-bit
/// signed integers, saturating on overflow to `i16::MIN`.
#[target_feature(enable = "simd128")]
pub fn i16x8_sub_sat(a: v128, b: v128) -> v128;

/// Subtracts two 128-bit vectors as if they were two packed eight 16-bit
/// unsigned integers, saturating on overflow to 0.
#[target_feature(enable = "simd128")]
pub fn u16x8_sub_sat(a: v128, b: v128) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L2446).
