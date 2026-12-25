# NEON `vmul`, `vmul_n` and `vmul_lane` for `f16` and `f32`: multiply

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmul`

```rust
/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmul_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vmul_f16(a: float16x4_t, b: float16x4_t) -> float16x4_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vmulq_f16(a: float16x8_t, b: float16x8_t) -> float16x8_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmul_f32)
#[target_feature(enable = "neon")]
pub fn vmul_f32(a: float32x2_t, b: float32x2_t) -> float32x2_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulq_f32)
#[target_feature(enable = "neon")]
pub fn vmulq_f32(a: float32x4_t, b: float32x4_t) -> float32x4_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmul_lane_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vmul_lane_f16(a: float16x4_t, v: float16x4_t, const LANE: i32) -> float16x4_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulq_lane_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vmulq_lane_f16(a: float16x8_t, v: float16x4_t, const LANE: i32) -> float16x8_t;

/// Floating-point multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmul_lane_f32)
#[target_feature(enable = "neon")]
pub fn vmul_lane_f32(a: float32x2_t, b: float32x2_t, const LANE: i32) -> float32x2_t;
```

```rust
/// Floating-point multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmul_laneq_f32)
#[target_feature(enable = "neon")]
pub fn vmul_laneq_f32(a: float32x2_t, b: float32x4_t, const LANE: i32) -> float32x2_t;

/// Floating-point multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulq_lane_f32)
#[target_feature(enable = "neon")]
pub fn vmulq_lane_f32(a: float32x4_t, b: float32x2_t, const LANE: i32) -> float32x4_t;

/// Floating-point multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulq_laneq_f32)
#[target_feature(enable = "neon")]
pub fn vmulq_laneq_f32(a: float32x4_t, b: float32x4_t, const LANE: i32) -> float32x4_t;

/// Vector multiply by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmul_n_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vmul_n_f16(a: float16x4_t, b: f16) -> float16x4_t;

/// Vector multiply by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulq_n_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vmulq_n_f16(a: float16x8_t, b: f16) -> float16x8_t;

/// Vector multiply by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmul_n_f32)
#[target_feature(enable = "neon")]
pub fn vmul_n_f32(a: float32x2_t, b: f32) -> float32x2_t;

/// Vector multiply by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulq_n_f32)
#[target_feature(enable = "neon")]
pub fn vmulq_n_f32(a: float32x4_t, b: f32) -> float32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L32297).
