# NEON `vqrdmulh`, `vqrdmulh_n` and `vqrdmulh_lane`: saturating doubling multiply, rounded high half

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqrdmulh_lane`, `vqrdmulhq_lane`, `vqrdmulh_laneq` and `vqrdmulhq_laneq` for `s16` and `s32`

```rust
/// Vector rounding saturating doubling multiply high by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmulh_lane_s16)
#[target_feature(enable = "neon")]
pub fn vqrdmulh_lane_s16(a: int16x4_t, b: int16x4_t, const LANE: i32) -> int16x4_t;

/// Vector rounding saturating doubling multiply high by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmulh_lane_s32)
#[target_feature(enable = "neon")]
pub fn vqrdmulh_lane_s32(a: int32x2_t, b: int32x2_t, const LANE: i32) -> int32x2_t;

/// Vector rounding saturating doubling multiply high by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmulh_laneq_s16)
#[target_feature(enable = "neon")]
pub fn vqrdmulh_laneq_s16(a: int16x4_t, b: int16x8_t, const LANE: i32) -> int16x4_t;

/// Vector rounding saturating doubling multiply high by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmulh_laneq_s32)
#[target_feature(enable = "neon")]
pub fn vqrdmulh_laneq_s32(a: int32x2_t, b: int32x4_t, const LANE: i32) -> int32x2_t;

/// Vector rounding saturating doubling multiply high by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmulhq_lane_s16)
#[target_feature(enable = "neon")]
pub fn vqrdmulhq_lane_s16(a: int16x8_t, b: int16x4_t, const LANE: i32) -> int16x8_t;

/// Vector rounding saturating doubling multiply high by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmulhq_lane_s32)
#[target_feature(enable = "neon")]
pub fn vqrdmulhq_lane_s32(a: int32x4_t, b: int32x2_t, const LANE: i32) -> int32x4_t;

/// Vector rounding saturating doubling multiply high by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmulhq_laneq_s16)
#[target_feature(enable = "neon")]
pub fn vqrdmulhq_laneq_s16(a: int16x8_t, b: int16x8_t, const LANE: i32) -> int16x8_t;

/// Vector rounding saturating doubling multiply high by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmulhq_laneq_s32)
#[target_feature(enable = "neon")]
pub fn vqrdmulhq_laneq_s32(a: int32x4_t, b: int32x4_t, const LANE: i32) -> int32x4_t;
```

## `vqrdmulh`, `vqrdmulhq`, `vqrdmulh_n` and `vqrdmulhq_n` for `s16` and `s32`

```rust
/// Vector saturating rounding doubling multiply high with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmulh_n_s16)
#[target_feature(enable = "neon")]
pub fn vqrdmulh_n_s16(a: int16x4_t, b: i16) -> int16x4_t;

/// Vector saturating rounding doubling multiply high with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmulhq_n_s16)
#[target_feature(enable = "neon")]
pub fn vqrdmulhq_n_s16(a: int16x8_t, b: i16) -> int16x8_t;

/// Vector saturating rounding doubling multiply high with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmulh_n_s32)
#[target_feature(enable = "neon")]
pub fn vqrdmulh_n_s32(a: int32x2_t, b: i32) -> int32x2_t;

/// Vector saturating rounding doubling multiply high with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmulhq_n_s32)
#[target_feature(enable = "neon")]
pub fn vqrdmulhq_n_s32(a: int32x4_t, b: i32) -> int32x4_t;

/// Signed saturating rounding doubling multiply returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmulh_s16)
#[target_feature(enable = "neon")]
pub fn vqrdmulh_s16(a: int16x4_t, b: int16x4_t) -> int16x4_t;

/// Signed saturating rounding doubling multiply returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmulhq_s16)
#[target_feature(enable = "neon")]
pub fn vqrdmulhq_s16(a: int16x8_t, b: int16x8_t) -> int16x8_t;

/// Signed saturating rounding doubling multiply returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmulh_s32)
#[target_feature(enable = "neon")]
pub fn vqrdmulh_s32(a: int32x2_t, b: int32x2_t) -> int32x2_t;

/// Signed saturating rounding doubling multiply returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmulhq_s32)
#[target_feature(enable = "neon")]
pub fn vqrdmulhq_s32(a: int32x4_t, b: int32x4_t) -> int32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L38745).
