# AArch64 NEON `vfms_lane` and `vfms_laneq` for `f32` and `f64`: fused multiply-subtract by a lane

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vfms_lane`, `vfmsq_lane`, `vfms_laneq` and `vfmsq_laneq` for `f32`

```rust
/// Floating-point fused multiply-subtract to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfms_lane_f32)
#[target_feature(enable = "neon")]
pub fn vfms_lane_f32(
    a: float32x2_t,
    b: float32x2_t,
    c: float32x2_t,
    const LANE: i32,
) -> float32x2_t;

/// Floating-point fused multiply-subtract to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfms_laneq_f32)
#[target_feature(enable = "neon")]
pub fn vfms_laneq_f32(
    a: float32x2_t,
    b: float32x2_t,
    c: float32x4_t,
    const LANE: i32,
) -> float32x2_t;

/// Floating-point fused multiply-subtract to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmsq_lane_f32)
#[target_feature(enable = "neon")]
pub fn vfmsq_lane_f32(
    a: float32x4_t,
    b: float32x4_t,
    c: float32x2_t,
    const LANE: i32,
) -> float32x4_t;

/// Floating-point fused multiply-subtract to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmsq_laneq_f32)
#[target_feature(enable = "neon")]
pub fn vfmsq_laneq_f32(
    a: float32x4_t,
    b: float32x4_t,
    c: float32x4_t,
    const LANE: i32,
) -> float32x4_t;
```

## `vfms_lane`, `vfmsq_lane`, `vfms_laneq` and `vfmsq_laneq` for `f64`

```rust
/// Floating-point fused multiply-subtract to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmsq_laneq_f64)
#[target_feature(enable = "neon")]
pub fn vfmsq_laneq_f64(
    a: float64x2_t,
    b: float64x2_t,
    c: float64x2_t,
    const LANE: i32,
) -> float64x2_t;

/// Floating-point fused multiply-subtract to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfms_lane_f64)
#[target_feature(enable = "neon")]
pub fn vfms_lane_f64(
    a: float64x1_t,
    b: float64x1_t,
    c: float64x1_t,
    const LANE: i32,
) -> float64x1_t;

/// Floating-point fused multiply-subtract to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfms_laneq_f64)
#[target_feature(enable = "neon")]
pub fn vfms_laneq_f64(
    a: float64x1_t,
    b: float64x1_t,
    c: float64x2_t,
    const LANE: i32,
) -> float64x1_t;

/// Floating-point fused multiply-subtract to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmsq_lane_f64)
#[target_feature(enable = "neon")]
pub fn vfmsq_lane_f64(
    a: float64x2_t,
    b: float64x2_t,
    c: float64x1_t,
    const LANE: i32,
) -> float64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L9610).
