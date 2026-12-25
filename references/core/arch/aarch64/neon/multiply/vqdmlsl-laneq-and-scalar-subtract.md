# AArch64 NEON `vqdmlsl_laneq`, `vqdmlslh` and `vqdmlsls`: saturating doubling multiply-subtract long

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqdmlsl`

```rust
/// Vector widening saturating doubling multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmlsl_laneq_s16)
#[target_feature(enable = "neon")]
pub fn vqdmlsl_laneq_s16(
    a: int32x4_t,
    b: int16x4_t,
    c: int16x8_t,
    const N: i32,
) -> int32x4_t;

/// Vector widening saturating doubling multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmlsl_laneq_s32)
#[target_feature(enable = "neon")]
pub fn vqdmlsl_laneq_s32(
    a: int64x2_t,
    b: int32x2_t,
    c: int32x4_t,
    const N: i32,
) -> int64x2_t;
```

## `vqdmlslh`

```rust
/// Signed saturating doubling multiply-subtract long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmlslh_lane_s16)
#[target_feature(enable = "neon")]
pub fn vqdmlslh_lane_s16(a: i32, b: i16, c: int16x4_t, const LANE: i32) -> i32;

/// Signed saturating doubling multiply-subtract long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmlslh_laneq_s16)
#[target_feature(enable = "neon")]
pub fn vqdmlslh_laneq_s16(a: i32, b: i16, c: int16x8_t, const LANE: i32) -> i32;

/// Signed saturating doubling multiply-subtract long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmlslh_s16)
#[target_feature(enable = "neon")]
pub fn vqdmlslh_s16(a: i32, b: i16, c: i16) -> i32;
```

## `vqdmlsls`

```rust
/// Signed saturating doubling multiply-subtract long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmlsls_lane_s32)
#[target_feature(enable = "neon")]
pub fn vqdmlsls_lane_s32(a: i64, b: i32, c: int32x2_t, const LANE: i32) -> i64;

/// Signed saturating doubling multiply-subtract long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmlsls_laneq_s32)
#[target_feature(enable = "neon")]
pub fn vqdmlsls_laneq_s32(a: i64, b: i32, c: int32x4_t, const LANE: i32) -> i64;

/// Signed saturating doubling multiply-subtract long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmlsls_s32)
#[target_feature(enable = "neon")]
pub fn vqdmlsls_s32(a: i64, b: i32, c: i32) -> i64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L16506).
