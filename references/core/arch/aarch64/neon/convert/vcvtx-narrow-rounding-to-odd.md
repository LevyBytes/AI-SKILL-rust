# AArch64 NEON `vcvtx_f32_f64`, `vcvtx_high_f32_f64` and `vcvtxd_f32_f64`: `f64` to `f32`, rounding to odd

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcvtx`

```rust
/// Floating-point convert to lower precision narrow, rounding to odd
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtx_f32_f64)
#[target_feature(enable = "neon")]
pub fn vcvtx_f32_f64(a: float64x2_t) -> float32x2_t;
```

## `vcvtx_high`

```rust
/// Floating-point convert to lower precision narrow, rounding to odd
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtx_high_f32_f64)
#[target_feature(enable = "neon")]
pub fn vcvtx_high_f32_f64(a: float32x2_t, b: float64x2_t) -> float32x4_t;
```

## `vcvtxd`

```rust
/// Floating-point convert to lower precision narrow, rounding to odd
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtxd_f32_f64)
#[target_feature(enable = "neon")]
pub fn vcvtxd_f32_f64(a: f64) -> f32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L7857).
