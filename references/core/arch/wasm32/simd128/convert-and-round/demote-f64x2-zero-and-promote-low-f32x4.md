# WebAssembly SIMD conversion between `f32` and `f64`: `f32x4_demote_f64x2_zero` and `f64x2_promote_low_f32x4`

SIMD128 intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.54.0 unless an entry says otherwise.

## `demote_f64x2_zero`

```rust
/// Conversion of the two double-precision floating point lanes to two lower
/// single-precision lanes of the result. The two higher lanes of the result are
/// initialized to zero. If the conversion result is not representable as a
/// single-precision floating point number, it is rounded to the nearest-even
/// representable number.
#[target_feature(enable = "simd128")]
pub fn f32x4_demote_f64x2_zero(a: v128) -> v128;
```

## `promote_low_f32x4`

```rust
/// Conversion of the two lower single-precision floating point lanes to the two
/// double-precision lanes of the result.
#[target_feature(enable = "simd128")]
pub fn f64x2_promote_low_f32x4(a: v128) -> v128;
```

Source: [`simd128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/simd128.rs#L4246).
