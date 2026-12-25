# NEON `vdup_lane` and `vdup_laneq` for `s64` and `u64`: broadcast of a lane

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vdup_lane`, `vdupq_lane`, `vdup_laneq` and `vdupq_laneq` for `s64`

```rust
/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_lane_s64)
#[target_feature(enable = "neon")]
pub fn vdup_lane_s64(a: int64x1_t, const N: i32) -> int64x1_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_laneq_s64)
#[target_feature(enable = "neon")]
pub fn vdup_laneq_s64(a: int64x2_t, const N: i32) -> int64x1_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_lane_s64)
#[target_feature(enable = "neon")]
pub fn vdupq_lane_s64(a: int64x1_t, const N: i32) -> int64x2_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_laneq_s64)
#[target_feature(enable = "neon")]
pub fn vdupq_laneq_s64(a: int64x2_t, const N: i32) -> int64x2_t;
```

## `vdup_lane`, `vdupq_lane`, `vdup_laneq` and `vdupq_laneq` for `u64`

```rust
/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_lane_u64)
#[target_feature(enable = "neon")]
pub fn vdup_lane_u64(a: uint64x1_t, const N: i32) -> uint64x1_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_laneq_u64)
#[target_feature(enable = "neon")]
pub fn vdup_laneq_u64(a: uint64x2_t, const N: i32) -> uint64x1_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_lane_u64)
#[target_feature(enable = "neon")]
pub fn vdupq_lane_u64(a: uint64x1_t, const N: i32) -> uint64x2_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_laneq_u64)
#[target_feature(enable = "neon")]
pub fn vdupq_laneq_u64(a: uint64x2_t, const N: i32) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L11134).
