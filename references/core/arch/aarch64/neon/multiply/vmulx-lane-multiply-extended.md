# AArch64 NEON `vmulx_lane` and `vmulx_laneq`: multiply extended by a lane

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmulx`

```rust
/// Floating-point multiply extended
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulx_lane_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vmulx_lane_f16(a: float16x4_t, b: float16x4_t, const LANE: i32) -> float16x4_t;

/// Floating-point multiply extended
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulx_laneq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vmulx_laneq_f16(a: float16x4_t, b: float16x8_t, const LANE: i32) -> float16x4_t;

/// Floating-point multiply extended
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulxq_lane_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vmulxq_lane_f16(a: float16x8_t, b: float16x4_t, const LANE: i32) -> float16x8_t;

/// Floating-point multiply extended
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulxq_laneq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vmulxq_laneq_f16(a: float16x8_t, b: float16x8_t, const LANE: i32) -> float16x8_t;

/// Floating-point multiply extended
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulx_lane_f32)
#[target_feature(enable = "neon")]
pub fn vmulx_lane_f32(a: float32x2_t, b: float32x2_t, const LANE: i32) -> float32x2_t;

/// Floating-point multiply extended
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulx_laneq_f32)
#[target_feature(enable = "neon")]
pub fn vmulx_laneq_f32(a: float32x2_t, b: float32x4_t, const LANE: i32) -> float32x2_t;

/// Floating-point multiply extended
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulxq_lane_f32)
#[target_feature(enable = "neon")]
pub fn vmulxq_lane_f32(a: float32x4_t, b: float32x2_t, const LANE: i32) -> float32x4_t;
```

```rust
/// Floating-point multiply extended
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulxq_laneq_f32)
#[target_feature(enable = "neon")]
pub fn vmulxq_laneq_f32(a: float32x4_t, b: float32x4_t, const LANE: i32) -> float32x4_t;

/// Floating-point multiply extended
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulxq_laneq_f64)
#[target_feature(enable = "neon")]
pub fn vmulxq_laneq_f64(a: float64x2_t, b: float64x2_t, const LANE: i32) -> float64x2_t;

/// Floating-point multiply extended
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulx_lane_f64)
#[target_feature(enable = "neon")]
pub fn vmulx_lane_f64(a: float64x1_t, b: float64x1_t, const LANE: i32) -> float64x1_t;

/// Floating-point multiply extended
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulx_laneq_f64)
#[target_feature(enable = "neon")]
pub fn vmulx_laneq_f64(a: float64x1_t, b: float64x2_t, const LANE: i32) -> float64x1_t;

/// Floating-point multiply extended
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulxq_lane_f64)
#[target_feature(enable = "neon")]
pub fn vmulxq_lane_f64(a: float64x2_t, b: float64x1_t, const LANE: i32) -> float64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L13884).
