# AArch64 NEON `vqdmlsl_high`: saturating doubling multiply-subtract long of upper halves

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqdmlsl_high`

```rust
/// Signed saturating doubling multiply-subtract long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmlsl_high_lane_s16)
#[target_feature(enable = "neon")]
pub fn vqdmlsl_high_lane_s16(
    a: int32x4_t,
    b: int16x8_t,
    c: int16x4_t,
    const N: i32,
) -> int32x4_t;

/// Signed saturating doubling multiply-subtract long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmlsl_high_laneq_s16)
#[target_feature(enable = "neon")]
pub fn vqdmlsl_high_laneq_s16(
    a: int32x4_t,
    b: int16x8_t,
    c: int16x8_t,
    const N: i32,
) -> int32x4_t;

/// Signed saturating doubling multiply-subtract long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmlsl_high_lane_s32)
#[target_feature(enable = "neon")]
pub fn vqdmlsl_high_lane_s32(
    a: int64x2_t,
    b: int32x4_t,
    c: int32x2_t,
    const N: i32,
) -> int64x2_t;

/// Signed saturating doubling multiply-subtract long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmlsl_high_laneq_s32)
#[target_feature(enable = "neon")]
pub fn vqdmlsl_high_laneq_s32(
    a: int64x2_t,
    b: int32x4_t,
    c: int32x4_t,
    const N: i32,
) -> int64x2_t;
```

```rust
/// Signed saturating doubling multiply-subtract long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmlsl_high_n_s16)
#[target_feature(enable = "neon")]
pub fn vqdmlsl_high_n_s16(a: int32x4_t, b: int16x8_t, c: i16) -> int32x4_t;

/// Signed saturating doubling multiply-subtract long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmlsl_high_s16)
#[target_feature(enable = "neon")]
pub fn vqdmlsl_high_s16(a: int32x4_t, b: int16x8_t, c: int16x8_t) -> int32x4_t;

/// Signed saturating doubling multiply-subtract long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmlsl_high_n_s32)
#[target_feature(enable = "neon")]
pub fn vqdmlsl_high_n_s32(a: int64x2_t, b: int32x4_t, c: i32) -> int64x2_t;

/// Signed saturating doubling multiply-subtract long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmlsl_high_s32)
#[target_feature(enable = "neon")]
pub fn vqdmlsl_high_s32(a: int64x2_t, b: int32x4_t, c: int32x4_t) -> int64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L16426).
