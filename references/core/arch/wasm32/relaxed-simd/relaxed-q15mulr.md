# WebAssembly relaxed Q15 multiply: `i16x8_relaxed_q15mulr`

Relaxed SIMD intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.82.0.

## `relaxed_q15mulr`

```rust
/// A relaxed version of `i16x8_relaxed_q15mulr` where if both lanes are
/// `i16::MIN` then the result is either `i16::MIN` or `i16::MAX`.
// Also named u16x8_relaxed_q15mulr
#[target_feature(enable = "relaxed-simd")]
pub fn i16x8_relaxed_q15mulr(a: v128, b: v128) -> v128;
```

Source: [`relaxed_simd.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/relaxed_simd.rs#L310).
