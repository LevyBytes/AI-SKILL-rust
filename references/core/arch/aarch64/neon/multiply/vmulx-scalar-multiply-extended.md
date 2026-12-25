# AArch64 NEON `vmulxd`, `vmulxs` and `vmulxh`: multiply extended of scalars

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmulxd`

```rust
/// Floating-point multiply extended
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulxd_f64)
#[target_feature(enable = "neon")]
pub fn vmulxd_f64(a: f64, b: f64) -> f64;

/// Floating-point multiply extended
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulxd_lane_f64)
#[target_feature(enable = "neon")]
pub fn vmulxd_lane_f64(a: f64, b: float64x1_t, const LANE: i32) -> f64;

/// Floating-point multiply extended
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulxd_laneq_f64)
#[target_feature(enable = "neon")]
pub fn vmulxd_laneq_f64(a: f64, b: float64x2_t, const LANE: i32) -> f64;
```

## `vmulxs`

```rust
/// Floating-point multiply extended
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulxs_f32)
#[target_feature(enable = "neon")]
pub fn vmulxs_f32(a: f32, b: f32) -> f32;

/// Floating-point multiply extended
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulxs_lane_f32)
#[target_feature(enable = "neon")]
pub fn vmulxs_lane_f32(a: f32, b: float32x2_t, const LANE: i32) -> f32;

/// Floating-point multiply extended
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulxs_laneq_f32)
#[target_feature(enable = "neon")]
pub fn vmulxs_laneq_f32(a: f32, b: float32x4_t, const LANE: i32) -> f32;
```

## `vmulxh`

```rust
/// Floating-point multiply extended
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulxh_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vmulxh_f16(a: f16, b: f16) -> f16;

/// Floating-point multiply extended
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulxh_lane_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vmulxh_lane_f16(a: f16, b: float16x4_t, const LANE: i32) -> f16;

/// Floating-point multiply extended
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulxh_laneq_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vmulxh_laneq_f16(a: f16, b: float16x8_t, const LANE: i32) -> f16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L14027).
