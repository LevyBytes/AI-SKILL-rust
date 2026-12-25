# AArch64 NEON `vqrdmlah`, `vqrdmlahq`, `vqrdmlahh` and `vqrdmlahs`: accumulating rounded doubling products

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqrdmlah`

```rust
/// Signed saturating rounding doubling multiply accumulate returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmlah_s16)
// Stable since 1.62.0
#[target_feature(enable = "rdm")]
pub fn vqrdmlah_s16(a: int16x4_t, b: int16x4_t, c: int16x4_t) -> int16x4_t;

/// Signed saturating rounding doubling multiply accumulate returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmlahq_s16)
// Stable since 1.62.0
#[target_feature(enable = "rdm")]
pub fn vqrdmlahq_s16(a: int16x8_t, b: int16x8_t, c: int16x8_t) -> int16x8_t;

/// Signed saturating rounding doubling multiply accumulate returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmlah_s32)
// Stable since 1.62.0
#[target_feature(enable = "rdm")]
pub fn vqrdmlah_s32(a: int32x2_t, b: int32x2_t, c: int32x2_t) -> int32x2_t;

/// Signed saturating rounding doubling multiply accumulate returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmlahq_s32)
// Stable since 1.62.0
#[target_feature(enable = "rdm")]
pub fn vqrdmlahq_s32(a: int32x4_t, b: int32x4_t, c: int32x4_t) -> int32x4_t;
```

## `vqrdmlahh`

```rust
/// Signed saturating rounding doubling multiply accumulate returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmlahh_lane_s16)
// Stable since 1.62.0
#[target_feature(enable = "rdm")]
pub fn vqrdmlahh_lane_s16(a: i16, b: i16, c: int16x4_t, const LANE: i32) -> i16;

/// Signed saturating rounding doubling multiply accumulate returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmlahh_laneq_s16)
// Stable since 1.62.0
#[target_feature(enable = "rdm")]
pub fn vqrdmlahh_laneq_s16(a: i16, b: i16, c: int16x8_t, const LANE: i32) -> i16;

/// Signed saturating rounding doubling multiply accumulate returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmlahh_s16)
// Stable since 1.62.0
#[target_feature(enable = "rdm")]
pub fn vqrdmlahh_s16(a: i16, b: i16, c: i16) -> i16;
```

## `vqrdmlahs`

```rust
/// Signed saturating rounding doubling multiply accumulate returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmlahs_lane_s32)
// Stable since 1.62.0
#[target_feature(enable = "rdm")]
pub fn vqrdmlahs_lane_s32(a: i32, b: i32, c: int32x2_t, const LANE: i32) -> i32;

/// Signed saturating rounding doubling multiply accumulate returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmlahs_laneq_s32)
// Stable since 1.62.0
#[target_feature(enable = "rdm")]
pub fn vqrdmlahs_laneq_s32(a: i32, b: i32, c: int32x4_t, const LANE: i32) -> i32;

/// Signed saturating rounding doubling multiply accumulate returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmlahs_s32)
// Stable since 1.62.0
#[target_feature(enable = "rdm")]
pub fn vqrdmlahs_s32(a: i32, b: i32, c: i32) -> i32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L17240).
