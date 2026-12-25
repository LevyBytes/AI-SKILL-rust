# NEON `vqdmlsl`, `vqdmlsl_n` and `vqdmlsl_lane`: saturating doubling multiply-subtract long

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqdmlsl`

```rust
/// Vector widening saturating doubling multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmlsl_lane_s16)
#[target_feature(enable = "neon")]
pub fn vqdmlsl_lane_s16(
    a: int32x4_t,
    b: int16x4_t,
    c: int16x4_t,
    const N: i32,
) -> int32x4_t;

/// Vector widening saturating doubling multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmlsl_lane_s32)
#[target_feature(enable = "neon")]
pub fn vqdmlsl_lane_s32(
    a: int64x2_t,
    b: int32x2_t,
    c: int32x2_t,
    const N: i32,
) -> int64x2_t;

/// Vector widening saturating doubling multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmlsl_n_s16)
#[target_feature(enable = "neon")]
pub fn vqdmlsl_n_s16(a: int32x4_t, b: int16x4_t, c: i16) -> int32x4_t;

/// Vector widening saturating doubling multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmlsl_n_s32)
#[target_feature(enable = "neon")]
pub fn vqdmlsl_n_s32(a: int64x2_t, b: int32x2_t, c: i32) -> int64x2_t;

/// Signed saturating doubling multiply-subtract long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmlsl_s16)
#[target_feature(enable = "neon")]
pub fn vqdmlsl_s16(a: int32x4_t, b: int16x4_t, c: int16x4_t) -> int32x4_t;

/// Signed saturating doubling multiply-subtract long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmlsl_s32)
#[target_feature(enable = "neon")]
pub fn vqdmlsl_s32(a: int64x2_t, b: int32x2_t, c: int32x2_t) -> int64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L37732).
