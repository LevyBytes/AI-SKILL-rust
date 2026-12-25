# WebAssembly SIMD words to 64-bit lanes: `i64x2_extend_low_i32x4`, `i64x2_extend_high_i32x4` and the `u32x4` forms

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `extend_low_i32x4`

```rust
/// Converts low half of the smaller lane vector to a larger lane
/// vector, sign extended.
#[target_feature(enable = "simd128")]
pub fn i64x2_extend_low_i32x4(a: v128) -> v128;
```

## `extend_high_i32x4`

```rust
/// Converts high half of the smaller lane vector to a larger lane
/// vector, sign extended.
#[target_feature(enable = "simd128")]
pub fn i64x2_extend_high_i32x4(a: v128) -> v128;
```

## `extend_low_u32x4`

```rust
/// Converts low half of the smaller lane vector to a larger lane
/// vector, zero extended.
// Also named u64x2_extend_low_u32x4
#[target_feature(enable = "simd128")]
pub fn i64x2_extend_low_u32x4(a: v128) -> v128;
```

## `extend_high_u32x4`

```rust
/// Converts high half of the smaller lane vector to a larger lane
/// vector, zero extended.
// Also named u64x2_extend_high_u32x4
#[target_feature(enable = "simd128")]
pub fn i64x2_extend_high_u32x4(a: v128) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L3512).
