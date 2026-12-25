# NEON `vdup_lane` and `vdup_laneq` for `u8`, `u16` and `u32`: broadcast of a lane

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vdup`

```rust
/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_lane_u32)
#[target_feature(enable = "neon")]
pub fn vdup_lane_u32(a: uint32x2_t, const N: i32) -> uint32x2_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_lane_u32)
#[target_feature(enable = "neon")]
pub fn vdupq_lane_u32(a: uint32x2_t, const N: i32) -> uint32x4_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_laneq_u32)
#[target_feature(enable = "neon")]
pub fn vdup_laneq_u32(a: uint32x4_t, const N: i32) -> uint32x2_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_laneq_u32)
#[target_feature(enable = "neon")]
pub fn vdupq_laneq_u32(a: uint32x4_t, const N: i32) -> uint32x4_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_lane_u16)
#[target_feature(enable = "neon")]
pub fn vdup_lane_u16(a: uint16x4_t, const N: i32) -> uint16x4_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_lane_u16)
#[target_feature(enable = "neon")]
pub fn vdupq_lane_u16(a: uint16x4_t, const N: i32) -> uint16x8_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_laneq_u16)
#[target_feature(enable = "neon")]
pub fn vdup_laneq_u16(a: uint16x8_t, const N: i32) -> uint16x4_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_laneq_u16)
#[target_feature(enable = "neon")]
pub fn vdupq_laneq_u16(a: uint16x8_t, const N: i32) -> uint16x8_t;
```

```rust
/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_lane_u8)
#[target_feature(enable = "neon")]
pub fn vdup_lane_u8(a: uint8x8_t, const N: i32) -> uint8x8_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_lane_u8)
#[target_feature(enable = "neon")]
pub fn vdupq_lane_u8(a: uint8x8_t, const N: i32) -> uint8x16_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_laneq_u8)
#[target_feature(enable = "neon")]
pub fn vdup_laneq_u8(a: uint8x16_t, const N: i32) -> uint8x8_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_laneq_u8)
#[target_feature(enable = "neon")]
pub fn vdupq_laneq_u8(a: uint8x16_t, const N: i32) -> uint8x16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L10291).
