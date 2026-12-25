# NEON `vmla_lane` and `vmla_laneq` for signed integers: multiply-accumulate by a lane

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmla_lane`, `vmlaq_lane`, `vmla_laneq` and `vmlaq_laneq` for `s16`

```rust
/// Vector multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmla_lane_s16)
#[target_feature(enable = "neon")]
pub fn vmla_lane_s16(
    a: int16x4_t,
    b: int16x4_t,
    c: int16x4_t,
    const LANE: i32,
) -> int16x4_t;

/// Vector multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmla_laneq_s16)
#[target_feature(enable = "neon")]
pub fn vmla_laneq_s16(
    a: int16x4_t,
    b: int16x4_t,
    c: int16x8_t,
    const LANE: i32,
) -> int16x4_t;

/// Vector multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlaq_lane_s16)
#[target_feature(enable = "neon")]
pub fn vmlaq_lane_s16(
    a: int16x8_t,
    b: int16x8_t,
    c: int16x4_t,
    const LANE: i32,
) -> int16x8_t;

/// Vector multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlaq_laneq_s16)
#[target_feature(enable = "neon")]
pub fn vmlaq_laneq_s16(
    a: int16x8_t,
    b: int16x8_t,
    c: int16x8_t,
    const LANE: i32,
) -> int16x8_t;
```

## `vmla_lane`, `vmlaq_lane`, `vmla_laneq` and `vmlaq_laneq` for `s32`

```rust
/// Vector multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmla_lane_s32)
#[target_feature(enable = "neon")]
pub fn vmla_lane_s32(
    a: int32x2_t,
    b: int32x2_t,
    c: int32x2_t,
    const LANE: i32,
) -> int32x2_t;

/// Vector multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmla_laneq_s32)
#[target_feature(enable = "neon")]
pub fn vmla_laneq_s32(
    a: int32x2_t,
    b: int32x2_t,
    c: int32x4_t,
    const LANE: i32,
) -> int32x2_t;

/// Vector multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlaq_lane_s32)
#[target_feature(enable = "neon")]
pub fn vmlaq_lane_s32(
    a: int32x4_t,
    b: int32x4_t,
    c: int32x2_t,
    const LANE: i32,
) -> int32x4_t;

/// Vector multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlaq_laneq_s32)
#[target_feature(enable = "neon")]
pub fn vmlaq_laneq_s32(
    a: int32x4_t,
    b: int32x4_t,
    c: int32x4_t,
    const LANE: i32,
) -> int32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L28895).
