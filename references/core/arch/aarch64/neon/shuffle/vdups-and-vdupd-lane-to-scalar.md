# AArch64 NEON `vdups_lane` and `vdupd_lane`: one 32- or 64-bit lane as a scalar

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vdupd`

```rust
/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupd_lane_f64)
#[target_feature(enable = "neon")]
pub fn vdupd_lane_f64(a: float64x1_t, const N: i32) -> f64;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupd_lane_s64)
#[target_feature(enable = "neon")]
pub fn vdupd_lane_s64(a: int64x1_t, const N: i32) -> i64;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupd_lane_u64)
#[target_feature(enable = "neon")]
pub fn vdupd_lane_u64(a: uint64x1_t, const N: i32) -> u64;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupd_laneq_f64)
#[target_feature(enable = "neon")]
pub fn vdupd_laneq_f64(a: float64x2_t, const N: i32) -> f64;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupd_laneq_s64)
#[target_feature(enable = "neon")]
pub fn vdupd_laneq_s64(a: int64x2_t, const N: i32) -> i64;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupd_laneq_u64)
#[target_feature(enable = "neon")]
pub fn vdupd_laneq_u64(a: uint64x2_t, const N: i32) -> u64;
```

## `vdups`

```rust
/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdups_lane_f32)
#[target_feature(enable = "neon")]
pub fn vdups_lane_f32(a: float32x2_t, const N: i32) -> f32;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdups_lane_s32)
#[target_feature(enable = "neon")]
pub fn vdups_lane_s32(a: int32x2_t, const N: i32) -> i32;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdups_lane_u32)
#[target_feature(enable = "neon")]
pub fn vdups_lane_u32(a: uint32x2_t, const N: i32) -> u32;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdups_laneq_f32)
#[target_feature(enable = "neon")]
pub fn vdups_laneq_f32(a: float32x4_t, const N: i32) -> f32;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdups_laneq_s32)
#[target_feature(enable = "neon")]
pub fn vdups_laneq_s32(a: int32x4_t, const N: i32) -> i32;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdups_laneq_u32)
#[target_feature(enable = "neon")]
pub fn vdups_laneq_u32(a: uint32x4_t, const N: i32) -> u32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L8101).
