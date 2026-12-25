# WebAssembly SIMD word products as 64-bit lanes: `i64x2_extmul_low_i32x4`, `i64x2_extmul_high_i32x4` and the `u32x4` forms

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `extmul_low_i32x4`

```rust
/// Lane-wise integer extended multiplication producing twice wider result than
/// the inputs.
///
/// Equivalent of `i64x2_mul(i64x2_extend_low_i32x4_s(a), i64x2_extend_low_i32x4_s(b))`
#[target_feature(enable = "simd128")]
pub fn i64x2_extmul_low_i32x4(a: v128, b: v128) -> v128;
```

## `extmul_high_i32x4`

```rust
/// Lane-wise integer extended multiplication producing twice wider result than
/// the inputs.
///
/// Equivalent of `i64x2_mul(i64x2_extend_high_i32x4_s(a), i64x2_extend_high_i32x4_s(b))`
#[target_feature(enable = "simd128")]
pub fn i64x2_extmul_high_i32x4(a: v128, b: v128) -> v128;
```

## `extmul_low_u32x4`

```rust
/// Lane-wise integer extended multiplication producing twice wider result than
/// the inputs.
///
/// Equivalent of `i64x2_mul(i64x2_extend_low_i32x4_u(a), i64x2_extend_low_i32x4_u(b))`
// Also named u64x2_extmul_low_u32x4
#[target_feature(enable = "simd128")]
pub fn i64x2_extmul_low_u32x4(a: v128, b: v128) -> v128;
```

## `extmul_high_u32x4`

```rust
/// Lane-wise integer extended multiplication producing twice wider result than
/// the inputs.
///
/// Equivalent of `i64x2_mul(i64x2_extend_high_i32x4_u(a), i64x2_extend_high_i32x4_u(b))`
// Also named u64x2_extmul_high_u32x4
#[target_feature(enable = "simd128")]
pub fn i64x2_extmul_high_u32x4(a: v128, b: v128) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L3665).
