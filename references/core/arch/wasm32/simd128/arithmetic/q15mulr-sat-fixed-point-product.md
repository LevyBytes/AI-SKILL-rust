# WebAssembly SIMD Q15 multiply: `i16x8_q15mulr_sat`

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `q15mulr_sat`

```rust
/// Lane-wise saturating rounding multiplication in Q15 format.
#[target_feature(enable = "simd128")]
pub fn i16x8_q15mulr_sat(a: v128, b: v128) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L2578).
