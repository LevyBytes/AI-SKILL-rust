# NEON `vmls_lane` and `vmls_laneq` for signed integers: multiply-subtract by a lane

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmls_lane`, `vmlsq_lane`, `vmls_laneq` and `vmlsq_laneq` for `s16`

```rust
/// Vector multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmls_lane_s16)
#[target_feature(enable = "neon")]
pub fn vmls_lane_s16(
    a: int16x4_t,
    b: int16x4_t,
    c: int16x4_t,
    const LANE: i32,
) -> int16x4_t;

/// Vector multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmls_laneq_s16)
#[target_feature(enable = "neon")]
pub fn vmls_laneq_s16(
    a: int16x4_t,
    b: int16x4_t,
    c: int16x8_t,
    const LANE: i32,
) -> int16x4_t;

/// Vector multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlsq_lane_s16)
#[target_feature(enable = "neon")]
pub fn vmlsq_lane_s16(
    a: int16x8_t,
    b: int16x8_t,
    c: int16x4_t,
    const LANE: i32,
) -> int16x8_t;

/// Vector multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlsq_laneq_s16)
#[target_feature(enable = "neon")]
pub fn vmlsq_laneq_s16(
    a: int16x8_t,
    b: int16x8_t,
    c: int16x8_t,
    const LANE: i32,
) -> int16x8_t;
```

## `vmls_lane`, `vmlsq_lane`, `vmls_laneq` and `vmlsq_laneq` for `s32`

```rust
/// Vector multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmls_lane_s32)
#[target_feature(enable = "neon")]
pub fn vmls_lane_s32(
    a: int32x2_t,
    b: int32x2_t,
    c: int32x2_t,
    const LANE: i32,
) -> int32x2_t;

/// Vector multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmls_laneq_s32)
#[target_feature(enable = "neon")]
pub fn vmls_laneq_s32(
    a: int32x2_t,
    b: int32x2_t,
    c: int32x4_t,
    const LANE: i32,
) -> int32x2_t;

/// Vector multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlsq_lane_s32)
#[target_feature(enable = "neon")]
pub fn vmlsq_lane_s32(
    a: int32x4_t,
    b: int32x4_t,
    c: int32x2_t,
    const LANE: i32,
) -> int32x4_t;

/// Vector multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlsq_laneq_s32)
#[target_feature(enable = "neon")]
pub fn vmlsq_laneq_s32(
    a: int32x4_t,
    b: int32x4_t,
    c: int32x4_t,
    const LANE: i32,
) -> int32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L30269).
