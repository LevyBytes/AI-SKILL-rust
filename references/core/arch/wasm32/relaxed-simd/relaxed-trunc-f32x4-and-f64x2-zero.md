# WebAssembly relaxed float to integer: `i32x4_relaxed_trunc_f32x4`, `i32x4_relaxed_trunc_f64x2_zero` and the `u32x4` forms

Relaxed SIMD intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.82.0.

## `relaxed_trunc_f32x4`

```rust
/// A relaxed version of `i32x4_trunc_sat_f32x4(a)` converts the `f32` lanes
/// of `a` to signed 32-bit integers.
///
/// Values which don't fit in 32-bit integers or are NaN may have the same
/// result as `i32x4_trunc_sat_f32x4` or may return `i32::MIN`.
#[target_feature(enable = "relaxed-simd")]
pub fn i32x4_relaxed_trunc_f32x4(a: v128) -> v128;

/// A relaxed version of `u32x4_trunc_sat_f32x4(a)` converts the `f32` lanes
/// of `a` to unsigned 32-bit integers.
///
/// Values which don't fit in 32-bit unsigned integers or are NaN may have the
/// same result as `u32x4_trunc_sat_f32x4` or may return `u32::MAX`.
#[target_feature(enable = "relaxed-simd")]
pub fn u32x4_relaxed_trunc_f32x4(a: v128) -> v128;
```

## `relaxed_trunc_f64x2_zero`

```rust
/// A relaxed version of `i32x4_trunc_sat_f64x2_zero(a)` converts the `f64`
/// lanes of `a` to signed 32-bit integers and the upper two lanes are zero.
///
/// Values which don't fit in 32-bit integers or are NaN may have the same
/// result as `i32x4_trunc_sat_f32x4` or may return `i32::MIN`.
#[target_feature(enable = "relaxed-simd")]
pub fn i32x4_relaxed_trunc_f64x2_zero(a: v128) -> v128;

/// A relaxed version of `u32x4_trunc_sat_f64x2_zero(a)` converts the `f64`
/// lanes of `a` to unsigned 32-bit integers and the upper two lanes are zero.
///
/// Values which don't fit in 32-bit unsigned integers or are NaN may have the
/// same result as `u32x4_trunc_sat_f32x4` or may return `u32::MAX`.
#[target_feature(enable = "relaxed-simd")]
pub fn u32x4_relaxed_trunc_f64x2_zero(a: v128) -> v128;
```

Source: [`relaxed_simd.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/relaxed_simd.rs#L89).
