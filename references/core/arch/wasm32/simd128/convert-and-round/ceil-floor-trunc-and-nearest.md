# WebAssembly SIMD rounding: `f32x4_ceil`, `f32x4_floor`, `f32x4_trunc`, `f32x4_nearest` and the `f64x2` forms

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `ceil`

```rust
/// Lane-wise rounding to the nearest integral value not smaller than the input.
#[target_feature(enable = "simd128")]
pub fn f32x4_ceil(a: v128) -> v128;

/// Lane-wise rounding to the nearest integral value not smaller than the input.
#[target_feature(enable = "simd128")]
pub fn f64x2_ceil(a: v128) -> v128;
```

## `floor`

```rust
/// Lane-wise rounding to the nearest integral value not greater than the input.
#[target_feature(enable = "simd128")]
pub fn f32x4_floor(a: v128) -> v128;

/// Lane-wise rounding to the nearest integral value not greater than the input.
#[target_feature(enable = "simd128")]
pub fn f64x2_floor(a: v128) -> v128;
```

## `trunc`

```rust
/// Lane-wise rounding to the nearest integral value with the magnitude not
/// larger than the input.
#[target_feature(enable = "simd128")]
pub fn f32x4_trunc(a: v128) -> v128;

/// Lane-wise rounding to the nearest integral value with the magnitude not
/// larger than the input.
#[target_feature(enable = "simd128")]
pub fn f64x2_trunc(a: v128) -> v128;
```

## `nearest`

```rust
/// Lane-wise rounding to the nearest integral value; if two values are equally
/// near, rounds to the even one.
#[target_feature(enable = "simd128")]
pub fn f32x4_nearest(a: v128) -> v128;

/// Lane-wise rounding to the nearest integral value; if two values are equally
/// near, rounds to the even one.
#[target_feature(enable = "simd128")]
pub fn f64x2_nearest(a: v128) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L3768).
