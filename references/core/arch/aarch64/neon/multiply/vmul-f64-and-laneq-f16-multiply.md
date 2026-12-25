# AArch64 NEON `vmul` and `vmulq` for `f64`, by vector, lane or scalar, and `vmul_laneq_f16`: multiply

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmul`

```rust
/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmul_f64)
#[target_feature(enable = "neon")]
pub fn vmul_f64(a: float64x1_t, b: float64x1_t) -> float64x1_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulq_f64)
#[target_feature(enable = "neon")]
pub fn vmulq_f64(a: float64x2_t, b: float64x2_t) -> float64x2_t;

/// Floating-point multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmul_lane_f64)
#[target_feature(enable = "neon")]
pub fn vmul_lane_f64(a: float64x1_t, b: float64x1_t, const LANE: i32) -> float64x1_t;

/// Floating-point multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmul_laneq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vmul_laneq_f16(a: float16x4_t, b: float16x8_t, const LANE: i32) -> float16x4_t;

/// Floating-point multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulq_laneq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vmulq_laneq_f16(a: float16x8_t, b: float16x8_t, const LANE: i32) -> float16x8_t;

/// Floating-point multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmul_laneq_f64)
#[target_feature(enable = "neon")]
pub fn vmul_laneq_f64(a: float64x1_t, b: float64x2_t, const LANE: i32) -> float64x1_t;

/// Vector multiply by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmul_n_f64)
#[target_feature(enable = "neon")]
pub fn vmul_n_f64(a: float64x1_t, b: f64) -> float64x1_t;
```

```rust
/// Vector multiply by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulq_n_f64)
#[target_feature(enable = "neon")]
pub fn vmulq_n_f64(a: float64x2_t, b: f64) -> float64x2_t;

/// Floating-point multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulq_lane_f64)
#[target_feature(enable = "neon")]
pub fn vmulq_lane_f64(a: float64x2_t, b: float64x1_t, const LANE: i32) -> float64x2_t;

/// Floating-point multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulq_laneq_f64)
#[target_feature(enable = "neon")]
pub fn vmulq_laneq_f64(a: float64x2_t, b: float64x2_t, const LANE: i32) -> float64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L13370).
