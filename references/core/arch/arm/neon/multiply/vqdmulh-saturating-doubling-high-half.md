# NEON `vqdmulh`, `vqdmulh_n` and `vqdmulh_laneq`: saturating doubling multiply, high half

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqdmulh`

```rust
/// Vector saturating doubling multiply high by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmulh_laneq_s16)
#[target_feature(enable = "neon")]
pub fn vqdmulh_laneq_s16(a: int16x4_t, b: int16x8_t, const LANE: i32) -> int16x4_t;

/// Vector saturating doubling multiply high by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmulhq_laneq_s16)
#[target_feature(enable = "neon")]
pub fn vqdmulhq_laneq_s16(a: int16x8_t, b: int16x8_t, const LANE: i32) -> int16x8_t;

/// Vector saturating doubling multiply high by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmulh_laneq_s32)
#[target_feature(enable = "neon")]
pub fn vqdmulh_laneq_s32(a: int32x2_t, b: int32x4_t, const LANE: i32) -> int32x2_t;

/// Vector saturating doubling multiply high by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmulhq_laneq_s32)
#[target_feature(enable = "neon")]
pub fn vqdmulhq_laneq_s32(a: int32x4_t, b: int32x4_t, const LANE: i32) -> int32x4_t;

/// Vector saturating doubling multiply high with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmulh_n_s16)
#[target_feature(enable = "neon")]
pub fn vqdmulh_n_s16(a: int16x4_t, b: i16) -> int16x4_t;

/// Vector saturating doubling multiply high with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmulhq_n_s16)
#[target_feature(enable = "neon")]
pub fn vqdmulhq_n_s16(a: int16x8_t, b: i16) -> int16x8_t;

/// Vector saturating doubling multiply high with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmulh_n_s32)
#[target_feature(enable = "neon")]
pub fn vqdmulh_n_s32(a: int32x2_t, b: i32) -> int32x2_t;

/// Vector saturating doubling multiply high with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmulhq_n_s32)
#[target_feature(enable = "neon")]
pub fn vqdmulhq_n_s32(a: int32x4_t, b: i32) -> int32x4_t;
```

```rust
/// Signed saturating doubling multiply returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmulh_s16)
#[target_feature(enable = "neon")]
pub fn vqdmulh_s16(a: int16x4_t, b: int16x4_t) -> int16x4_t;

/// Signed saturating doubling multiply returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmulhq_s16)
#[target_feature(enable = "neon")]
pub fn vqdmulhq_s16(a: int16x8_t, b: int16x8_t) -> int16x8_t;

/// Signed saturating doubling multiply returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmulh_s32)
#[target_feature(enable = "neon")]
pub fn vqdmulh_s32(a: int32x2_t, b: int32x2_t) -> int32x2_t;

/// Signed saturating doubling multiply returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqdmulhq_s32)
#[target_feature(enable = "neon")]
pub fn vqdmulhq_s32(a: int32x4_t, b: int32x4_t) -> int32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L37866).
