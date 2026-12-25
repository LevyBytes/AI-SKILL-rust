# WebAssembly SIMD square root: `f32x4_sqrt` and `f64x2_sqrt`

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `sqrt`

```rust
/// Calculates the square root of each lane of a 128-bit vector interpreted as
/// four 32-bit floating point numbers.
#[target_feature(enable = "simd128")]
pub fn f32x4_sqrt(a: v128) -> v128;

/// Calculates the square root of each lane of a 128-bit vector interpreted as
/// two 64-bit floating point numbers.
#[target_feature(enable = "simd128")]
pub fn f64x2_sqrt(a: v128) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L3833).
