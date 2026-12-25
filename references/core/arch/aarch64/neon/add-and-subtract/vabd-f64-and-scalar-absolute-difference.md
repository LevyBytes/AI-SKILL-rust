# AArch64 NEON `vabd_f64`, `vabdq_f64`, `vabdd_f64`, `vabds_f32` and `vabdh_f16`: absolute difference

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vabd`

```rust
/// Absolute difference between the arguments of Floating
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabd_f64)
#[target_feature(enable = "neon")]
pub fn vabd_f64(a: float64x1_t, b: float64x1_t) -> float64x1_t;

/// Absolute difference between the arguments of Floating
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabdq_f64)
#[target_feature(enable = "neon")]
pub fn vabdq_f64(a: float64x2_t, b: float64x2_t) -> float64x2_t;
```

## `vabdd`

```rust
/// Floating-point absolute difference
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabdd_f64)
#[target_feature(enable = "neon")]
pub fn vabdd_f64(a: f64, b: f64) -> f64;
```

## `vabds`

```rust
/// Floating-point absolute difference
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabds_f32)
#[target_feature(enable = "neon")]
pub fn vabds_f32(a: f32, b: f32) -> f32;
```

## `vabdh`

```rust
/// Floating-point absolute difference
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabdh_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vabdh_f16(a: f16, b: f16) -> f16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L168).
