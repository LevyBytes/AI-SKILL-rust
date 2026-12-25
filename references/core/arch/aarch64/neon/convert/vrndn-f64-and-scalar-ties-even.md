# AArch64 NEON `vrndn_f64`, `vrndnq_f64`, `vrndns_f32` and `vrndnh_f16`: rounding to the nearest whole float, ties to even

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vrndn`

```rust
/// Floating-point round to integral, to nearest with ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndn_f64)
#[target_feature(enable = "neon")]
pub fn vrndn_f64(a: float64x1_t) -> float64x1_t;

/// Floating-point round to integral, to nearest with ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndnq_f64)
#[target_feature(enable = "neon")]
pub fn vrndnq_f64(a: float64x2_t) -> float64x2_t;
```

## `vrndnh`

```rust
/// Floating-point round to integral, toward minus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndnh_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vrndnh_f16(a: f16) -> f16;
```

## `vrndns`

```rust
/// Floating-point round to integral, to nearest with ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndns_f32)
#[target_feature(enable = "neon")]
pub fn vrndns_f32(a: f32) -> f32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L22362).
