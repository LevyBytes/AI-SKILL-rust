# AArch64 NEON `vqdmulh_lane`, `vqdmulhh` and `vqdmulhs`: saturating doubling multiply, high half

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqdmulh`

```rust
/// Vector saturating doubling multiply high by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmulh_lane_s16)
#[target_feature(enable = "neon")]
pub fn vqdmulh_lane_s16(a: int16x4_t, b: int16x4_t, const LANE: i32) -> int16x4_t;

/// Vector saturating doubling multiply high by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmulhq_lane_s16)
#[target_feature(enable = "neon")]
pub fn vqdmulhq_lane_s16(a: int16x8_t, b: int16x4_t, const LANE: i32) -> int16x8_t;

/// Vector saturating doubling multiply high by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmulh_lane_s32)
#[target_feature(enable = "neon")]
pub fn vqdmulh_lane_s32(a: int32x2_t, b: int32x2_t, const LANE: i32) -> int32x2_t;

/// Vector saturating doubling multiply high by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmulhq_lane_s32)
#[target_feature(enable = "neon")]
pub fn vqdmulhq_lane_s32(a: int32x4_t, b: int32x2_t, const LANE: i32) -> int32x4_t;
```

## `vqdmulhh`

```rust
/// Signed saturating doubling multiply returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmulhh_lane_s16)
#[target_feature(enable = "neon")]
pub fn vqdmulhh_lane_s16(a: i16, b: int16x4_t, const N: i32) -> i16;

/// Signed saturating doubling multiply returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmulhh_laneq_s16)
#[target_feature(enable = "neon")]
pub fn vqdmulhh_laneq_s16(a: i16, b: int16x8_t, const N: i32) -> i16;

/// Signed saturating doubling multiply returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmulhh_s16)
#[target_feature(enable = "neon")]
pub fn vqdmulhh_s16(a: i16, b: i16) -> i16;
```

## `vqdmulhs`

```rust
/// Signed saturating doubling multiply returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmulhs_s32)
#[target_feature(enable = "neon")]
pub fn vqdmulhs_s32(a: i32, b: i32) -> i32;

/// Signed saturating doubling multiply returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmulhs_lane_s32)
#[target_feature(enable = "neon")]
pub fn vqdmulhs_lane_s32(a: i32, b: int32x2_t, const N: i32) -> i32;

/// Signed saturating doubling multiply returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmulhs_laneq_s32)
#[target_feature(enable = "neon")]
pub fn vqdmulhs_laneq_s32(a: i32, b: int32x4_t, const N: i32) -> i32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L16592).
