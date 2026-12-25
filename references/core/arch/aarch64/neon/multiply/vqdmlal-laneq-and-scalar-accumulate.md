# AArch64 NEON `vqdmlal_laneq`, `vqdmlalh` and `vqdmlals`: saturating doubling multiply-accumulate long

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqdmlal`

```rust
/// Vector widening saturating doubling multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmlal_laneq_s16)
#[target_feature(enable = "neon")]
pub fn vqdmlal_laneq_s16(
    a: int32x4_t,
    b: int16x4_t,
    c: int16x8_t,
    const N: i32,
) -> int32x4_t;

/// Vector widening saturating doubling multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmlal_laneq_s32)
#[target_feature(enable = "neon")]
pub fn vqdmlal_laneq_s32(
    a: int64x2_t,
    b: int32x2_t,
    c: int32x4_t,
    const N: i32,
) -> int64x2_t;
```

## `vqdmlalh`

```rust
/// Signed saturating doubling multiply-add long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmlalh_lane_s16)
#[target_feature(enable = "neon")]
pub fn vqdmlalh_lane_s16(a: i32, b: i16, c: int16x4_t, const LANE: i32) -> i32;

/// Signed saturating doubling multiply-add long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmlalh_laneq_s16)
#[target_feature(enable = "neon")]
pub fn vqdmlalh_laneq_s16(a: i32, b: i16, c: int16x8_t, const LANE: i32) -> i32;

/// Signed saturating doubling multiply-add long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmlalh_s16)
#[target_feature(enable = "neon")]
pub fn vqdmlalh_s16(a: i32, b: i16, c: i16) -> i32;
```

## `vqdmlals`

```rust
/// Signed saturating doubling multiply-add long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmlals_lane_s32)
#[target_feature(enable = "neon")]
pub fn vqdmlals_lane_s32(a: i64, b: i32, c: int32x2_t, const LANE: i32) -> i64;

/// Signed saturating doubling multiply-add long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmlals_laneq_s32)
#[target_feature(enable = "neon")]
pub fn vqdmlals_laneq_s32(a: i64, b: i32, c: int32x4_t, const LANE: i32) -> i64;

/// Signed saturating doubling multiply-add long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmlals_s32)
#[target_feature(enable = "neon")]
pub fn vqdmlals_s32(a: i64, b: i32, c: i32) -> i64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L16340).
