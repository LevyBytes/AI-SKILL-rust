# WebAssembly relaxed minimum and maximum: `f32x4_relaxed_min`, `f32x4_relaxed_max` and the `f64x2` forms

Relaxed SIMD intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Stable since 1.82.0.

## `relaxed_min`

```rust
/// A relaxed version of `f32x4_min` which has implementation-specific behavior
/// when its operands are NaN or signed zeroes. For more information, see [the
/// WebAssembly
/// specification](https://webassembly.github.io/spec/core/exec/numerics.html#op-frelaxed-min).
#[target_feature(enable = "relaxed-simd")]
pub fn f32x4_relaxed_min(a: v128, b: v128) -> v128;

/// A relaxed version of `f64x2_min` which has implementation-specific behavior
/// when its operands are NaN or signed zeroes. For more information, see [the
/// WebAssembly
/// specification](https://webassembly.github.io/spec/core/exec/numerics.html#op-frelaxed-min).
#[target_feature(enable = "relaxed-simd")]
pub fn f64x2_relaxed_min(a: v128, b: v128) -> v128;
```

## `relaxed_max`

```rust
/// A relaxed version of `f32x4_max` which has implementation-specific behavior
/// when its operands are NaN or signed zeroes. For more information, see [the
/// WebAssembly
/// specification](https://webassembly.github.io/spec/core/exec/numerics.html#op-frelaxed-max).
#[target_feature(enable = "relaxed-simd")]
pub fn f32x4_relaxed_max(a: v128, b: v128) -> v128;

/// A relaxed version of `f64x2_max` which has implementation-specific behavior
/// when its operands are NaN or signed zeroes. For more information, see [the
/// WebAssembly
/// specification](https://webassembly.github.io/spec/core/exec/numerics.html#op-frelaxed-max).
#[target_feature(enable = "relaxed-simd")]
pub fn f64x2_relaxed_max(a: v128, b: v128) -> v128;
```

Source: [`relaxed_simd.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/relaxed_simd.rs#L260).
