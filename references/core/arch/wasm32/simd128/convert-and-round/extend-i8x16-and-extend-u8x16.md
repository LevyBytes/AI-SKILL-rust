# WebAssembly SIMD bytes to 16-bit lanes: `i16x8_extend_low_i8x16`, `i16x8_extend_high_i8x16` and the `u8x16` forms

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `extend_low_i8x16`

```rust
/// Converts low half of the smaller lane vector to a larger lane
/// vector, sign extended.
#[target_feature(enable = "simd128")]
pub fn i16x8_extend_low_i8x16(a: v128) -> v128;
```

## `extend_high_i8x16`

```rust
/// Converts high half of the smaller lane vector to a larger lane
/// vector, sign extended.
#[target_feature(enable = "simd128")]
pub fn i16x8_extend_high_i8x16(a: v128) -> v128;
```

## `extend_low_u8x16`

```rust
/// Converts low half of the smaller lane vector to a larger lane
/// vector, zero extended.
// Also named u16x8_extend_low_u8x16
#[target_feature(enable = "simd128")]
pub fn i16x8_extend_low_u8x16(a: v128) -> v128;
```

## `extend_high_u8x16`

```rust
/// Converts high half of the smaller lane vector to a larger lane
/// vector, zero extended.
// Also named u16x8_extend_high_u8x16
#[target_feature(enable = "simd128")]
pub fn i16x8_extend_high_u8x16(a: v128) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L2668).
