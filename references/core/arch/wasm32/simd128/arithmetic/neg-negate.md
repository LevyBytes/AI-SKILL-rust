# WebAssembly SIMD negate: `i8x16_neg` to `f64x2_neg`

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `neg`

```rust
/// Negates a 128-bit vectors interpreted as sixteen 8-bit signed integers
#[target_feature(enable = "simd128")]
pub fn i8x16_neg(a: v128) -> v128;

/// Negates a 128-bit vectors interpreted as eight 16-bit signed integers
#[target_feature(enable = "simd128")]
pub fn i16x8_neg(a: v128) -> v128;

/// Negates a 128-bit vectors interpreted as four 32-bit signed integers
#[target_feature(enable = "simd128")]
pub fn i32x4_neg(a: v128) -> v128;

/// Negates a 128-bit vectors interpreted as two 64-bit signed integers
#[target_feature(enable = "simd128")]
pub fn i64x2_neg(a: v128) -> v128;

/// Negates each lane of a 128-bit vector interpreted as four 32-bit floating
/// point numbers.
#[target_feature(enable = "simd128")]
pub fn f32x4_neg(a: v128) -> v128;

/// Negates each lane of a 128-bit vector interpreted as two 64-bit floating
/// point numbers.
#[target_feature(enable = "simd128")]
pub fn f64x2_neg(a: v128) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L2221).
