# NEON `vmul_lane` and `vmul_laneq` for integers: multiply by a lane

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmul_lane`, `vmulq_lane`, `vmul_laneq` and `vmulq_laneq` for `s16` and `s32`

```rust
/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmul_lane_s16)
#[target_feature(enable = "neon")]
pub fn vmul_lane_s16(a: int16x4_t, b: int16x4_t, const LANE: i32) -> int16x4_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulq_lane_s16)
#[target_feature(enable = "neon")]
pub fn vmulq_lane_s16(a: int16x8_t, b: int16x4_t, const LANE: i32) -> int16x8_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmul_lane_s32)
#[target_feature(enable = "neon")]
pub fn vmul_lane_s32(a: int32x2_t, b: int32x2_t, const LANE: i32) -> int32x2_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulq_lane_s32)
#[target_feature(enable = "neon")]
pub fn vmulq_lane_s32(a: int32x4_t, b: int32x2_t, const LANE: i32) -> int32x4_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmul_laneq_s16)
#[target_feature(enable = "neon")]
pub fn vmul_laneq_s16(a: int16x4_t, b: int16x8_t, const LANE: i32) -> int16x4_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulq_laneq_s16)
#[target_feature(enable = "neon")]
pub fn vmulq_laneq_s16(a: int16x8_t, b: int16x8_t, const LANE: i32) -> int16x8_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmul_laneq_s32)
#[target_feature(enable = "neon")]
pub fn vmul_laneq_s32(a: int32x2_t, b: int32x4_t, const LANE: i32) -> int32x2_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulq_laneq_s32)
#[target_feature(enable = "neon")]
pub fn vmulq_laneq_s32(a: int32x4_t, b: int32x4_t, const LANE: i32) -> int32x4_t;
```

## `vmul_lane`, `vmulq_lane`, `vmul_laneq` and `vmulq_laneq` for `u16` and `u32`

```rust
/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmul_lane_u16)
#[target_feature(enable = "neon")]
pub fn vmul_lane_u16(a: uint16x4_t, b: uint16x4_t, const LANE: i32) -> uint16x4_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulq_lane_u16)
#[target_feature(enable = "neon")]
pub fn vmulq_lane_u16(a: uint16x8_t, b: uint16x4_t, const LANE: i32) -> uint16x8_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmul_lane_u32)
#[target_feature(enable = "neon")]
pub fn vmul_lane_u32(a: uint32x2_t, b: uint32x2_t, const LANE: i32) -> uint32x2_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulq_lane_u32)
#[target_feature(enable = "neon")]
pub fn vmulq_lane_u32(a: uint32x4_t, b: uint32x2_t, const LANE: i32) -> uint32x4_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmul_laneq_u16)
#[target_feature(enable = "neon")]
pub fn vmul_laneq_u16(a: uint16x4_t, b: uint16x8_t, const LANE: i32) -> uint16x4_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulq_laneq_u16)
#[target_feature(enable = "neon")]
pub fn vmulq_laneq_u16(a: uint16x8_t, b: uint16x8_t, const LANE: i32) -> uint16x8_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmul_laneq_u32)
#[target_feature(enable = "neon")]
pub fn vmul_laneq_u32(a: uint32x2_t, b: uint32x4_t, const LANE: i32) -> uint32x2_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulq_laneq_u32)
#[target_feature(enable = "neon")]
pub fn vmulq_laneq_u32(a: uint32x4_t, b: uint32x4_t, const LANE: i32) -> uint32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L32523).
