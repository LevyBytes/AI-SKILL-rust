# WebAssembly SIMD inequality: `i8x16_ne` to `f64x2_ne`

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `ne`

```rust
/// Compares two 128-bit vectors as if they were two vectors of 16 eight-bit
/// integers.
///
/// Returns a new vector where each lane is all ones if the corresponding input elements
/// were not equal, or all zeros otherwise.
// Also named u8x16_ne
#[target_feature(enable = "simd128")]
pub fn i8x16_ne(a: v128, b: v128) -> v128;

/// Compares two 128-bit vectors as if they were two vectors of 8 sixteen-bit
/// integers.
///
/// Returns a new vector where each lane is all ones if the corresponding input elements
/// were not equal, or all zeros otherwise.
// Also named u16x8_ne
#[target_feature(enable = "simd128")]
pub fn i16x8_ne(a: v128, b: v128) -> v128;

/// Compares two 128-bit vectors as if they were two vectors of 4 thirty-two-bit
/// integers.
///
/// Returns a new vector where each lane is all ones if the corresponding input elements
/// were not equal, or all zeros otherwise.
// Also named u32x4_ne
#[target_feature(enable = "simd128")]
pub fn i32x4_ne(a: v128, b: v128) -> v128;

/// Compares two 128-bit vectors as if they were two vectors of 2 sixty-four-bit
/// integers.
///
/// Returns a new vector where each lane is all ones if the corresponding input elements
/// were not equal, or all zeros otherwise.
// Also named u64x2_ne
#[target_feature(enable = "simd128")]
pub fn i64x2_ne(a: v128, b: v128) -> v128;
```

```rust
/// Compares two 128-bit vectors as if they were two vectors of 4 thirty-two-bit
/// floating point numbers.
///
/// Returns a new vector where each lane is all ones if the corresponding input elements
/// were not equal, or all zeros otherwise.
#[target_feature(enable = "simd128")]
pub fn f32x4_ne(a: v128, b: v128) -> v128;

/// Compares two 128-bit vectors as if they were two vectors of 2 sixty-four-bit
/// floating point numbers.
///
/// Returns a new vector where each lane is all ones if the corresponding input elements
/// were not equal, or all zeros otherwise.
#[target_feature(enable = "simd128")]
pub fn f64x2_ne(a: v128, b: v128) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L1452).
