# AArch64 NEON `vfma_lane` and `vfma_laneq` for `f32` and `f64`: fused multiply-add by a lane

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vfma_lane`, `vfmaq_lane`, `vfma_laneq` and `vfmaq_laneq` for `f32`

```rust
/// Floating-point fused multiply-add to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfma_lane_f32)
#[target_feature(enable = "neon")]
pub fn vfma_lane_f32(
    a: float32x2_t,
    b: float32x2_t,
    c: float32x2_t,
    const LANE: i32,
) -> float32x2_t;

/// Floating-point fused multiply-add to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfma_laneq_f32)
#[target_feature(enable = "neon")]
pub fn vfma_laneq_f32(
    a: float32x2_t,
    b: float32x2_t,
    c: float32x4_t,
    const LANE: i32,
) -> float32x2_t;

/// Floating-point fused multiply-add to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmaq_lane_f32)
#[target_feature(enable = "neon")]
pub fn vfmaq_lane_f32(
    a: float32x4_t,
    b: float32x4_t,
    c: float32x2_t,
    const LANE: i32,
) -> float32x4_t;

/// Floating-point fused multiply-add to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmaq_laneq_f32)
#[target_feature(enable = "neon")]
pub fn vfmaq_laneq_f32(
    a: float32x4_t,
    b: float32x4_t,
    c: float32x4_t,
    const LANE: i32,
) -> float32x4_t;
```

## `vfma_lane`, `vfmaq_lane`, `vfma_laneq` and `vfmaq_laneq` for `f64`

```rust
/// Floating-point fused multiply-add to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmaq_laneq_f64)
#[target_feature(enable = "neon")]
pub fn vfmaq_laneq_f64(
    a: float64x2_t,
    b: float64x2_t,
    c: float64x2_t,
    const LANE: i32,
) -> float64x2_t;

/// Floating-point fused multiply-add to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfma_lane_f64)
#[target_feature(enable = "neon")]
pub fn vfma_lane_f64(
    a: float64x1_t,
    b: float64x1_t,
    c: float64x1_t,
    const LANE: i32,
) -> float64x1_t;

/// Floating-point fused multiply-add to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfma_laneq_f64)
#[target_feature(enable = "neon")]
pub fn vfma_laneq_f64(
    a: float64x1_t,
    b: float64x1_t,
    c: float64x2_t,
    const LANE: i32,
) -> float64x1_t;

/// Floating-point fused multiply-add to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmaq_lane_f64)
#[target_feature(enable = "neon")]
pub fn vfmaq_lane_f64(
    a: float64x2_t,
    b: float64x2_t,
    c: float64x1_t,
    const LANE: i32,
) -> float64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L8659).
