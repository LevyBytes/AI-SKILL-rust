# NEON `vqdmull`, `vqdmull_n` and `vqdmull_lane`: saturating doubling multiply long

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqdmull`

```rust
/// Vector saturating doubling long multiply by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmull_lane_s16)
#[target_feature(enable = "neon")]
pub fn vqdmull_lane_s16(a: int16x4_t, b: int16x4_t, const N: i32) -> int32x4_t;

/// Vector saturating doubling long multiply by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmull_lane_s32)
#[target_feature(enable = "neon")]
pub fn vqdmull_lane_s32(a: int32x2_t, b: int32x2_t, const N: i32) -> int64x2_t;

/// Vector saturating doubling long multiply with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmull_n_s16)
#[target_feature(enable = "neon")]
pub fn vqdmull_n_s16(a: int16x4_t, b: i16) -> int32x4_t;

/// Vector saturating doubling long multiply with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmull_n_s32)
#[target_feature(enable = "neon")]
pub fn vqdmull_n_s32(a: int32x2_t, b: i32) -> int64x2_t;

/// Signed saturating doubling multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmull_s16)
#[target_feature(enable = "neon")]
pub fn vqdmull_s16(a: int16x4_t, b: int16x4_t) -> int32x4_t;

/// Signed saturating doubling multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmull_s32)
#[target_feature(enable = "neon")]
pub fn vqdmull_s32(a: int32x2_t, b: int32x2_t) -> int64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L38162).
