# NEON `vmlal`, `vmlal_n` and `vmlal_lane` for signed integers: widening multiply-accumulate

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmlal`

```rust
/// Vector widening multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlal_lane_s16)
#[target_feature(enable = "neon")]
pub fn vmlal_lane_s16(
    a: int32x4_t,
    b: int16x4_t,
    c: int16x4_t,
    const LANE: i32,
) -> int32x4_t;

/// Vector widening multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlal_laneq_s16)
#[target_feature(enable = "neon")]
pub fn vmlal_laneq_s16(
    a: int32x4_t,
    b: int16x4_t,
    c: int16x8_t,
    const LANE: i32,
) -> int32x4_t;

/// Vector widening multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlal_lane_s32)
#[target_feature(enable = "neon")]
pub fn vmlal_lane_s32(
    a: int64x2_t,
    b: int32x2_t,
    c: int32x2_t,
    const LANE: i32,
) -> int64x2_t;

/// Vector widening multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlal_laneq_s32)
#[target_feature(enable = "neon")]
pub fn vmlal_laneq_s32(
    a: int64x2_t,
    b: int32x2_t,
    c: int32x4_t,
    const LANE: i32,
) -> int64x2_t;
```

```rust
/// Vector widening multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlal_n_s16)
#[target_feature(enable = "neon")]
pub fn vmlal_n_s16(a: int32x4_t, b: int16x4_t, c: i16) -> int32x4_t;

/// Vector widening multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlal_n_s32)
#[target_feature(enable = "neon")]
pub fn vmlal_n_s32(a: int64x2_t, b: int32x2_t, c: i32) -> int64x2_t;

/// Signed multiply-add long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlal_s8)
#[target_feature(enable = "neon")]
pub fn vmlal_s8(a: int16x8_t, b: int8x8_t, c: int8x8_t) -> int16x8_t;

/// Signed multiply-add long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlal_s16)
#[target_feature(enable = "neon")]
pub fn vmlal_s16(a: int32x4_t, b: int16x4_t, c: int16x4_t) -> int32x4_t;

/// Signed multiply-add long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlal_s32)
#[target_feature(enable = "neon")]
pub fn vmlal_s32(a: int64x2_t, b: int32x2_t, c: int32x2_t) -> int64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L29725).
