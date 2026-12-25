# WebAssembly SIMD division: `f32x4_div` and `f64x2_div`

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `div`

```rust
/// Lane-wise division of two 128-bit vectors interpreted as four 32-bit
/// floating point numbers.
#[target_feature(enable = "simd128")]
pub fn f32x4_div(a: v128, b: v128) -> v128;

/// Lane-wise divide of two 128-bit vectors interpreted as two 64-bit
/// floating point numbers.
#[target_feature(enable = "simd128")]
pub fn f64x2_div(a: v128, b: v128) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L3877).
