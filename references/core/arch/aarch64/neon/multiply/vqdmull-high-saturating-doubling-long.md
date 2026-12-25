# AArch64 NEON `vqdmull_high`: saturating doubling multiply long of upper halves

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqdmull_high`

```rust
/// Signed saturating doubling multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmull_high_lane_s16)
#[target_feature(enable = "neon")]
pub fn vqdmull_high_lane_s16(a: int16x8_t, b: int16x4_t, const N: i32) -> int32x4_t;

/// Signed saturating doubling multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmull_high_laneq_s32)
#[target_feature(enable = "neon")]
pub fn vqdmull_high_laneq_s32(a: int32x4_t, b: int32x4_t, const N: i32) -> int64x2_t;

/// Signed saturating doubling multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmull_high_lane_s32)
#[target_feature(enable = "neon")]
pub fn vqdmull_high_lane_s32(a: int32x4_t, b: int32x2_t, const N: i32) -> int64x2_t;

/// Signed saturating doubling multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmull_high_laneq_s16)
#[target_feature(enable = "neon")]
pub fn vqdmull_high_laneq_s16(a: int16x8_t, b: int16x8_t, const N: i32) -> int32x4_t;

/// Signed saturating doubling multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmull_high_n_s16)
#[target_feature(enable = "neon")]
pub fn vqdmull_high_n_s16(a: int16x8_t, b: i16) -> int32x4_t;

/// Signed saturating doubling multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmull_high_n_s32)
#[target_feature(enable = "neon")]
pub fn vqdmull_high_n_s32(a: int32x4_t, b: i32) -> int64x2_t;

/// Signed saturating doubling multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmull_high_s16)
#[target_feature(enable = "neon")]
pub fn vqdmull_high_s16(a: int16x8_t, b: int16x8_t) -> int32x4_t;

/// Signed saturating doubling multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmull_high_s32)
#[target_feature(enable = "neon")]
pub fn vqdmull_high_s32(a: int32x4_t, b: int32x4_t) -> int64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L16706).
