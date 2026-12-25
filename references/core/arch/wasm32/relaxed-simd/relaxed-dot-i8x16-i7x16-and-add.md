# WebAssembly relaxed dot product: `i16x8_relaxed_dot_i8x16_i7x16` and `i32x4_relaxed_dot_i8x16_i7x16_add`

Relaxed SIMD intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.82.0.

## `relaxed_dot_i8x16_i7x16`

```rust
/// A relaxed dot-product instruction.
///
/// This instruction will perform pairwise products of the 8-bit values in `a`
/// and `b` and then accumulate adjacent pairs into 16-bit results producing a
/// final `i16x8` vector. The bytes of `a` are always interpreted as signed and
/// the bytes in `b` may be interpreted as signed or unsigned. If the top bit in
/// `b` isn't set then the value is the same regardless of whether it's signed
/// or unsigned.
///
/// The accumulation into 16-bit values may be saturated on some platforms, and
/// on other platforms it may wrap-around on overflow.
// Also named u16x8_relaxed_dot_i8x16_i7x16
#[target_feature(enable = "relaxed-simd")]
pub fn i16x8_relaxed_dot_i8x16_i7x16(a: v128, b: v128) -> v128;
```

## `relaxed_dot_i8x16_i7x16_add`

```rust
/// Similar to [`i16x8_relaxed_dot_i8x16_i7x16`] except that the intermediate
/// `i16x8` result is fed into `i32x4_extadd_pairwise_i16x8` followed by
/// `i32x4_add` to add the value `c` to the result.
// Also named u32x4_relaxed_dot_i8x16_i7x16_add
#[target_feature(enable = "relaxed-simd")]
pub fn i32x4_relaxed_dot_i8x16_i7x16_add(a: v128, b: v128, c: v128) -> v128;
```

Source: [`relaxed_simd.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/relaxed_simd.rs#L333).
