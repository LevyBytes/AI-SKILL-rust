# WebAssembly SIMD halfword products as 32-bit lanes: `i32x4_extmul_low_i16x8`, `i32x4_extmul_high_i16x8` and the `u16x8` forms

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `extmul_low_i16x8`

```rust
/// Lane-wise integer extended multiplication producing twice wider result than
/// the inputs.
///
/// Equivalent of `i32x4_mul(i32x4_extend_low_i16x8_s(a), i32x4_extend_low_i16x8_s(b))`
#[target_feature(enable = "simd128")]
pub fn i32x4_extmul_low_i16x8(a: v128, b: v128) -> v128;
```

## `extmul_high_i16x8`

```rust
/// Lane-wise integer extended multiplication producing twice wider result than
/// the inputs.
///
/// Equivalent of `i32x4_mul(i32x4_extend_high_i16x8_s(a), i32x4_extend_high_i16x8_s(b))`
#[target_feature(enable = "simd128")]
pub fn i32x4_extmul_high_i16x8(a: v128, b: v128) -> v128;
```

## `extmul_low_u16x8`

```rust
/// Lane-wise integer extended multiplication producing twice wider result than
/// the inputs.
///
/// Equivalent of `i32x4_mul(i32x4_extend_low_u16x8(a), i32x4_extend_low_u16x8(b))`
// Also named u32x4_extmul_low_u16x8
#[target_feature(enable = "simd128")]
pub fn i32x4_extmul_low_u16x8(a: v128, b: v128) -> v128;
```

## `extmul_high_u16x8`

```rust
/// Lane-wise integer extended multiplication producing twice wider result than
/// the inputs.
///
/// Equivalent of `i32x4_mul(i32x4_extend_high_u16x8(a), i32x4_extend_high_u16x8(b))`
// Also named u32x4_extmul_high_u16x8
#[target_feature(enable = "simd128")]
pub fn i32x4_extmul_high_u16x8(a: v128, b: v128) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L3357).
