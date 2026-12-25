# WebAssembly relaxed multiply-add: `f32x4_relaxed_madd`, `f32x4_relaxed_nmadd` and the `f64x2` forms

Relaxed SIMD intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.82.0.

## `relaxed_madd`

```rust
/// Computes `a * b + c` with either one rounding or two roundings.
#[target_feature(enable = "relaxed-simd")]
pub fn f32x4_relaxed_madd(a: v128, b: v128, c: v128) -> v128;

/// Computes `a * b + c` with either one rounding or two roundings.
#[target_feature(enable = "relaxed-simd")]
pub fn f64x2_relaxed_madd(a: v128, b: v128, c: v128) -> v128;
```

## `relaxed_nmadd`

```rust
/// Computes `-a * b + c` with either one rounding or two roundings.
#[target_feature(enable = "relaxed-simd")]
pub fn f32x4_relaxed_nmadd(a: v128, b: v128, c: v128) -> v128;

/// Computes `-a * b + c` with either one rounding or two roundings.
#[target_feature(enable = "relaxed-simd")]
pub fn f64x2_relaxed_nmadd(a: v128, b: v128, c: v128) -> v128;
```

Source: [`relaxed_simd.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/relaxed_simd.rs#L141).
