# AArch64 NEON `vfmad_lane`, `vfmas_lane`, `vfmah_f16` and `vfmah_lane`: fused multiply-add of scalars

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vfmad`

```rust
/// Floating-point fused multiply-add to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmad_lane_f64)
#[target_feature(enable = "neon")]
pub fn vfmad_lane_f64(a: f64, b: f64, c: float64x1_t, const LANE: i32) -> f64;

/// Floating-point fused multiply-add to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmad_laneq_f64)
#[target_feature(enable = "neon")]
pub fn vfmad_laneq_f64(a: f64, b: f64, c: float64x2_t, const LANE: i32) -> f64;
```

## `vfmah`

```rust
/// Floating-point fused multiply-add to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmah_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vfmah_f16(a: f16, b: f16, c: f16) -> f16;

/// Floating-point fused multiply-add to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmah_lane_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vfmah_lane_f16(a: f16, b: f16, v: float16x4_t, const LANE: i32) -> f16;

/// Floating-point fused multiply-add to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmah_laneq_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vfmah_laneq_f16(a: f16, b: f16, v: float16x8_t, const LANE: i32) -> f16;
```

## `vfmas`

```rust
/// Floating-point fused multiply-add to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmas_lane_f32)
#[target_feature(enable = "neon")]
pub fn vfmas_lane_f32(a: f32, b: f32, c: float32x2_t, const LANE: i32) -> f32;

/// Floating-point fused multiply-add to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmas_laneq_f32)
#[target_feature(enable = "neon")]
pub fn vfmas_laneq_f32(a: f32, b: f32, c: float32x4_t, const LANE: i32) -> f32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L8793).
