# WebAssembly SIMD dot product: `i32x4_dot_i16x8`

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `dot_i16x8`

```rust
/// Lane-wise multiply signed 16-bit integers in the two input vectors and add
/// adjacent pairs of the full 32-bit results.
#[target_feature(enable = "simd128")]
pub fn i32x4_dot_i16x8(a: v128, b: v128) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L3344).
