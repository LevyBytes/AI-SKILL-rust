# WebAssembly relaxed swizzle: `i8x16_relaxed_swizzle`

Relaxed SIMD intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.82.0.

## `relaxed_swizzle`

```rust
/// A relaxed version of `i8x16_swizzle(a, s)` which selects lanes from `a`
/// using indices in `s`.
///
/// Indices in the range `[0,15]` will select the `i`-th element of `a`.
/// If the high bit of any element of `s` is set (meaning 128 or greater) then
/// the corresponding output lane is guaranteed to be zero. Otherwise if the
/// element of `s` is within the range `[16,128)` then the output lane is either
/// 0 or `a[s[i] % 16]` depending on the implementation.
// Also named u8x16_relaxed_swizzle
#[target_feature(enable = "relaxed-simd")]
pub fn i8x16_relaxed_swizzle(a: v128, s: v128) -> v128;
```

Source: [`relaxed_simd.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/relaxed_simd.rs#L72).
