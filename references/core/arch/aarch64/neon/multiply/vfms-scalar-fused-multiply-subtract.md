# AArch64 NEON `vfmsd_lane`, `vfmss_lane`, `vfmsh_f16` and `vfmsh_lane`: fused multiply-subtract of scalars

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vfmsh`

```rust
/// Floating-point fused multiply-subtract from accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmsh_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vfmsh_f16(a: f16, b: f16, c: f16) -> f16;

/// Floating-point fused multiply-subtract from accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmsh_lane_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vfmsh_lane_f16(a: f16, b: f16, v: float16x4_t, const LANE: i32) -> f16;

/// Floating-point fused multiply-subtract from accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmsh_laneq_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vfmsh_laneq_f16(a: f16, b: f16, v: float16x8_t, const LANE: i32) -> f16;
```

## `vfmss`

```rust
/// Floating-point fused multiply-subtract to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmss_lane_f32)
#[target_feature(enable = "neon")]
pub fn vfmss_lane_f32(a: f32, b: f32, c: float32x2_t, const LANE: i32) -> f32;

/// Floating-point fused multiply-subtract to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmss_laneq_f32)
#[target_feature(enable = "neon")]
pub fn vfmss_laneq_f32(a: f32, b: f32, c: float32x4_t, const LANE: i32) -> f32;
```

## `vfmsd`

```rust
/// Floating-point fused multiply-subtract to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmsd_lane_f64)
#[target_feature(enable = "neon")]
pub fn vfmsd_lane_f64(a: f64, b: f64, c: float64x1_t, const LANE: i32) -> f64;

/// Floating-point fused multiply-subtract to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmsd_laneq_f64)
#[target_feature(enable = "neon")]
pub fn vfmsd_laneq_f64(a: f64, b: f64, c: float64x2_t, const LANE: i32) -> f64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L9744).
