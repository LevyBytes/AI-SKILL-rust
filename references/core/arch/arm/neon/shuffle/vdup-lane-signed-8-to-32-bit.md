# NEON `vdup_lane` and `vdup_laneq` for `s8`, `s16` and `s32`: broadcast of a lane

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vdup`

```rust
/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_lane_s32)
#[target_feature(enable = "neon")]
pub fn vdup_lane_s32(a: int32x2_t, const N: i32) -> int32x2_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_lane_s32)
#[target_feature(enable = "neon")]
pub fn vdupq_lane_s32(a: int32x2_t, const N: i32) -> int32x4_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_laneq_s32)
#[target_feature(enable = "neon")]
pub fn vdup_laneq_s32(a: int32x4_t, const N: i32) -> int32x2_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_laneq_s32)
#[target_feature(enable = "neon")]
pub fn vdupq_laneq_s32(a: int32x4_t, const N: i32) -> int32x4_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_lane_s16)
#[target_feature(enable = "neon")]
pub fn vdup_lane_s16(a: int16x4_t, const N: i32) -> int16x4_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_lane_s16)
#[target_feature(enable = "neon")]
pub fn vdupq_lane_s16(a: int16x4_t, const N: i32) -> int16x8_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_laneq_s16)
#[target_feature(enable = "neon")]
pub fn vdup_laneq_s16(a: int16x8_t, const N: i32) -> int16x4_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_laneq_s16)
#[target_feature(enable = "neon")]
pub fn vdupq_laneq_s16(a: int16x8_t, const N: i32) -> int16x8_t;
```

```rust
/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_lane_s8)
#[target_feature(enable = "neon")]
pub fn vdup_lane_s8(a: int8x8_t, const N: i32) -> int8x8_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_lane_s8)
#[target_feature(enable = "neon")]
pub fn vdupq_lane_s8(a: int8x8_t, const N: i32) -> int8x16_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_laneq_s8)
#[target_feature(enable = "neon")]
pub fn vdup_laneq_s8(a: int8x16_t, const N: i32) -> int8x8_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_laneq_s8)
#[target_feature(enable = "neon")]
pub fn vdupq_laneq_s8(a: int8x16_t, const N: i32) -> int8x16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L10239).
