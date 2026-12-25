# AArch64 NEON `vqdmull_laneq`, `vqdmullh` and `vqdmulls`: saturating doubling multiply long

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqdmull`

```rust
/// Vector saturating doubling long multiply by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmull_laneq_s16)
#[target_feature(enable = "neon")]
pub fn vqdmull_laneq_s16(a: int16x4_t, b: int16x8_t, const N: i32) -> int32x4_t;

/// Vector saturating doubling long multiply by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmull_laneq_s32)
#[target_feature(enable = "neon")]
pub fn vqdmull_laneq_s32(a: int32x2_t, b: int32x4_t, const N: i32) -> int64x2_t;
```

## `vqdmullh`

```rust
/// Signed saturating doubling multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmullh_lane_s16)
#[target_feature(enable = "neon")]
pub fn vqdmullh_lane_s16(a: i16, b: int16x4_t, const N: i32) -> i32;

/// Signed saturating doubling multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmullh_laneq_s16)
#[target_feature(enable = "neon")]
pub fn vqdmullh_laneq_s16(a: i16, b: int16x8_t, const N: i32) -> i32;

/// Signed saturating doubling multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmullh_s16)
#[target_feature(enable = "neon")]
pub fn vqdmullh_s16(a: i16, b: i16) -> i32;
```

## `vqdmulls`

```rust
/// Signed saturating doubling multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmulls_laneq_s32)
#[target_feature(enable = "neon")]
pub fn vqdmulls_laneq_s32(a: i32, b: int32x4_t, const N: i32) -> i64;

/// Signed saturating doubling multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmulls_lane_s32)
#[target_feature(enable = "neon")]
pub fn vqdmulls_lane_s32(a: i32, b: int32x2_t, const N: i32) -> i64;

/// Signed saturating doubling multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmulls_s32)
#[target_feature(enable = "neon")]
pub fn vqdmulls_s32(a: i32, b: i32) -> i64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L16802).
