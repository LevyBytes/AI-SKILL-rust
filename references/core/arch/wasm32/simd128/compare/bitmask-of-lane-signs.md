# WebAssembly SIMD scalar mask from lanes: `i8x16_bitmask` to `i64x2_bitmask`

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `bitmask`

```rust
/// Extracts the high bit for each lane in `a` and produce a scalar mask with
/// all bits concatenated.
// Also named u8x16_bitmask
#[target_feature(enable = "simd128")]
pub fn i8x16_bitmask(a: v128) -> u16;

/// Extracts the high bit for each lane in `a` and produce a scalar mask with
/// all bits concatenated.
// Also named u16x8_bitmask
#[target_feature(enable = "simd128")]
pub fn i16x8_bitmask(a: v128) -> u8;

/// Extracts the high bit for each lane in `a` and produce a scalar mask with
/// all bits concatenated.
// Also named u32x4_bitmask
#[target_feature(enable = "simd128")]
pub fn i32x4_bitmask(a: v128) -> u8;

/// Extracts the high bit for each lane in `a` and produce a scalar mask with
/// all bits concatenated.
// Also named u64x2_bitmask
#[target_feature(enable = "simd128")]
pub fn i64x2_bitmask(a: v128) -> u8;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L2258).
