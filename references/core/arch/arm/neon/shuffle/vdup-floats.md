# NEON `vdup_n`, `vdup_lane` and `vdup_laneq` for `f16` and `f32`: broadcast

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vdup`

```rust
/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_lane_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vdup_lane_f16(a: float16x4_t, const N: i32) -> float16x4_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_lane_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vdupq_lane_f16(a: float16x4_t, const N: i32) -> float16x8_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_lane_f32)
#[target_feature(enable = "neon")]
pub fn vdup_lane_f32(a: float32x2_t, const N: i32) -> float32x2_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_lane_f32)
#[target_feature(enable = "neon")]
pub fn vdupq_lane_f32(a: float32x2_t, const N: i32) -> float32x4_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_laneq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vdup_laneq_f16(a: float16x8_t, const N: i32) -> float16x4_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_laneq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vdupq_laneq_f16(a: float16x8_t, const N: i32) -> float16x8_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_laneq_f32)
#[target_feature(enable = "neon")]
pub fn vdup_laneq_f32(a: float32x4_t, const N: i32) -> float32x2_t;
```

```rust
/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_laneq_f32)
#[target_feature(enable = "neon")]
pub fn vdupq_laneq_f32(a: float32x4_t, const N: i32) -> float32x4_t;

/// Create a new vector with all lanes set to a value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_n_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon")]
pub fn vdup_n_f16(a: f16) -> float16x4_t;

/// Create a new vector with all lanes set to a value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_n_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon")]
pub fn vdupq_n_f16(a: f16) -> float16x8_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_n_f32)
#[target_feature(enable = "neon")]
pub fn vdup_n_f32(value: f32) -> float32x2_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_n_f32)
#[target_feature(enable = "neon")]
pub fn vdupq_n_f32(value: f32) -> float32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L10077).
