# WebAssembly SIMD byte products as 16-bit lanes: `i16x8_extmul_low_i8x16`, `i16x8_extmul_high_i8x16` and the `u8x16` forms

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `extmul_low_i8x16`

```rust
/// Lane-wise integer extended multiplication producing twice wider result than
/// the inputs.
///
/// Equivalent of `i16x8_mul(i16x8_extend_low_i8x16(a), i16x8_extend_low_i8x16(b))`
#[target_feature(enable = "simd128")]
pub fn i16x8_extmul_low_i8x16(a: v128, b: v128) -> v128;
```

## `extmul_high_i8x16`

```rust
/// Lane-wise integer extended multiplication producing twice wider result than
/// the inputs.
///
/// Equivalent of `i16x8_mul(i16x8_extend_high_i8x16(a), i16x8_extend_high_i8x16(b))`
#[target_feature(enable = "simd128")]
pub fn i16x8_extmul_high_i8x16(a: v128, b: v128) -> v128;
```

## `extmul_low_u8x16`

```rust
/// Lane-wise integer extended multiplication producing twice wider result than
/// the inputs.
///
/// Equivalent of `i16x8_mul(i16x8_extend_low_u8x16(a), i16x8_extend_low_u8x16(b))`
// Also named u16x8_extmul_low_u8x16
#[target_feature(enable = "simd128")]
pub fn i16x8_extmul_low_u8x16(a: v128, b: v128) -> v128;
```

## `extmul_high_u8x16`

```rust
/// Lane-wise integer extended multiplication producing twice wider result than
/// the inputs.
///
/// Equivalent of `i16x8_mul(i16x8_extend_high_u8x16(a), i16x8_extend_high_u8x16(b))`
// Also named u16x8_extmul_high_u8x16
#[target_feature(enable = "simd128")]
pub fn i16x8_extmul_high_u8x16(a: v128, b: v128) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L2944).
