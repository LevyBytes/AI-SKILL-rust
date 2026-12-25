# AArch64 NEON `vqrdmulhh` and `vqrdmulhs`: saturating doubling multiply of scalars, rounded high half

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqrdmulhh`

```rust
/// Signed saturating rounding doubling multiply returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmulhh_lane_s16)
#[target_feature(enable = "neon")]
pub fn vqrdmulhh_lane_s16(a: i16, b: int16x4_t, const LANE: i32) -> i16;

/// Signed saturating rounding doubling multiply returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmulhh_laneq_s16)
#[target_feature(enable = "neon")]
pub fn vqrdmulhh_laneq_s16(a: i16, b: int16x8_t, const LANE: i32) -> i16;

/// Signed saturating rounding doubling multiply returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmulhh_s16)
#[target_feature(enable = "neon")]
pub fn vqrdmulhh_s16(a: i16, b: i16) -> i16;
```

## `vqrdmulhs`

```rust
/// Signed saturating rounding doubling multiply returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmulhs_lane_s32)
#[target_feature(enable = "neon")]
pub fn vqrdmulhs_lane_s32(a: i32, b: int32x2_t, const LANE: i32) -> i32;

/// Signed saturating rounding doubling multiply returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmulhs_laneq_s32)
#[target_feature(enable = "neon")]
pub fn vqrdmulhs_laneq_s32(a: i32, b: int32x4_t, const LANE: i32) -> i32;

/// Signed saturating rounding doubling multiply returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmulhs_s32)
#[target_feature(enable = "neon")]
pub fn vqrdmulhs_s32(a: i32, b: i32) -> i32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L17601).
