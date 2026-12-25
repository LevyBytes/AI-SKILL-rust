# WebAssembly SIMD multiply: `i16x8_mul` to `f64x2_mul`

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `mul`

```rust
/// Multiplies two 128-bit vectors as if they were two packed eight 16-bit
/// signed integers.
// Also named u16x8_mul
#[target_feature(enable = "simd128")]
pub fn i16x8_mul(a: v128, b: v128) -> v128;

/// Multiplies two 128-bit vectors as if they were two packed four 32-bit
/// signed integers.
// Also named u32x4_mul
#[target_feature(enable = "simd128")]
pub fn i32x4_mul(a: v128, b: v128) -> v128;

/// Multiplies two 128-bit vectors as if they were two packed two 64-bit integers.
// Also named u64x2_mul
#[target_feature(enable = "simd128")]
pub fn i64x2_mul(a: v128, b: v128) -> v128;

/// Lane-wise multiplication of two 128-bit vectors interpreted as four 32-bit
/// floating point numbers.
#[target_feature(enable = "simd128")]
pub fn f32x4_mul(a: v128, b: v128) -> v128;

/// Lane-wise multiply of two 128-bit vectors interpreted as two 64-bit
/// floating point numbers.
#[target_feature(enable = "simd128")]
pub fn f64x2_mul(a: v128, b: v128) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L2866).
