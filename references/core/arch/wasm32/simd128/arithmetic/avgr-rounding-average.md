# WebAssembly SIMD rounding average: `u8x16_avgr` and `u16x8_avgr`

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `avgr`

```rust
/// Lane-wise rounding average.
#[target_feature(enable = "simd128")]
pub fn u8x16_avgr(a: v128, b: v128) -> v128;

/// Lane-wise rounding average.
#[target_feature(enable = "simd128")]
pub fn u16x8_avgr(a: v128, b: v128) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L2519).
