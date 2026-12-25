# WebAssembly SIMD pseudo-minimum and pseudo-maximum: `f32x4_pmin`, `f32x4_pmax` and the `f64x2` forms

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `pmin`

```rust
/// Lane-wise minimum value, defined as `b < a ? b : a`
#[target_feature(enable = "simd128")]
pub fn f32x4_pmin(a: v128, b: v128) -> v128;

/// Lane-wise minimum value, defined as `b < a ? b : a`
#[target_feature(enable = "simd128")]
pub fn f64x2_pmin(a: v128, b: v128) -> v128;
```

## `pmax`

```rust
/// Lane-wise maximum value, defined as `a < b ? b : a`
#[target_feature(enable = "simd128")]
pub fn f32x4_pmax(a: v128, b: v128) -> v128;

/// Lane-wise maximum value, defined as `a < b ? b : a`
#[target_feature(enable = "simd128")]
pub fn f64x2_pmax(a: v128, b: v128) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L3909).
