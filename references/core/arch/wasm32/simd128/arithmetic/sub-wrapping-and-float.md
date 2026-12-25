# WebAssembly SIMD subtract: `i8x16_sub` to `f64x2_sub`

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `sub`

```rust
/// Subtracts two 128-bit vectors as if they were two packed sixteen 8-bit integers.
// Also named u8x16_sub
#[target_feature(enable = "simd128")]
pub fn i8x16_sub(a: v128, b: v128) -> v128;

/// Subtracts two 128-bit vectors as if they were two packed eight 16-bit integers.
// Also named u16x8_sub
#[target_feature(enable = "simd128")]
pub fn i16x8_sub(a: v128, b: v128) -> v128;

/// Subtracts two 128-bit vectors as if they were two packed four 32-bit integers.
// Also named u32x4_sub
#[target_feature(enable = "simd128")]
pub fn i32x4_sub(a: v128, b: v128) -> v128;

/// Subtracts two 128-bit vectors as if they were two packed two 64-bit integers.
// Also named u64x2_sub
#[target_feature(enable = "simd128")]
pub fn i64x2_sub(a: v128, b: v128) -> v128;

/// Lane-wise subtraction of two 128-bit vectors interpreted as four 32-bit
/// floating point numbers.
#[target_feature(enable = "simd128")]
pub fn f32x4_sub(a: v128, b: v128) -> v128;

/// Lane-wise subtract of two 128-bit vectors interpreted as two 64-bit
/// floating point numbers.
#[target_feature(enable = "simd128")]
pub fn f64x2_sub(a: v128, b: v128) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L2432).
