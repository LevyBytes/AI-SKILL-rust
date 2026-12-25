# WebAssembly SIMD integer to float: `f32x4_convert_i32x4`, `f64x2_convert_low_i32x4` and the `u32x4` forms

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `convert_i32x4`

```rust
/// Converts a 128-bit vector interpreted as four 32-bit signed integers into a
/// 128-bit vector of four 32-bit floating point numbers.
#[target_feature(enable = "simd128")]
pub fn f32x4_convert_i32x4(a: v128) -> v128;
```

## `convert_u32x4`

```rust
/// Converts a 128-bit vector interpreted as four 32-bit unsigned integers into a
/// 128-bit vector of four 32-bit floating point numbers.
#[target_feature(enable = "simd128")]
pub fn f32x4_convert_u32x4(a: v128) -> v128;
```

## `convert_low_i32x4`

```rust
/// Lane-wise conversion from integer to floating point.
#[target_feature(enable = "simd128")]
pub fn f64x2_convert_low_i32x4(a: v128) -> v128;
```

## `convert_low_u32x4`

```rust
/// Lane-wise conversion from integer to floating point.
#[target_feature(enable = "simd128")]
pub fn f64x2_convert_low_u32x4(a: v128) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L4147).
