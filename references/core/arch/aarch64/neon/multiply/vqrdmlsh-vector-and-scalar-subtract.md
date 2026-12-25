# AArch64 NEON `vqrdmlsh`, `vqrdmlshq`, `vqrdmlshh` and `vqrdmlshs`: subtracting rounded doubling products

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqrdmlsh`

```rust
/// Signed saturating rounding doubling multiply subtract returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmlsh_s16)
// Stable since 1.62.0
#[target_feature(enable = "rdm")]
pub fn vqrdmlsh_s16(a: int16x4_t, b: int16x4_t, c: int16x4_t) -> int16x4_t;

/// Signed saturating rounding doubling multiply subtract returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmlshq_s16)
// Stable since 1.62.0
#[target_feature(enable = "rdm")]
pub fn vqrdmlshq_s16(a: int16x8_t, b: int16x8_t, c: int16x8_t) -> int16x8_t;

/// Signed saturating rounding doubling multiply subtract returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmlsh_s32)
// Stable since 1.62.0
#[target_feature(enable = "rdm")]
pub fn vqrdmlsh_s32(a: int32x2_t, b: int32x2_t, c: int32x2_t) -> int32x2_t;

/// Signed saturating rounding doubling multiply subtract returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmlshq_s32)
// Stable since 1.62.0
#[target_feature(enable = "rdm")]
pub fn vqrdmlshq_s32(a: int32x4_t, b: int32x4_t, c: int32x4_t) -> int32x4_t;
```

## `vqrdmlshh`

```rust
/// Signed saturating rounding doubling multiply subtract returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmlshh_lane_s16)
// Stable since 1.62.0
#[target_feature(enable = "rdm")]
pub fn vqrdmlshh_lane_s16(a: i16, b: i16, c: int16x4_t, const LANE: i32) -> i16;

/// Signed saturating rounding doubling multiply subtract returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmlshh_laneq_s16)
// Stable since 1.62.0
#[target_feature(enable = "rdm")]
pub fn vqrdmlshh_laneq_s16(a: i16, b: i16, c: int16x8_t, const LANE: i32) -> i16;

/// Signed saturating rounding doubling multiply subtract returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmlshh_s16)
// Stable since 1.62.0
#[target_feature(enable = "rdm")]
pub fn vqrdmlshh_s16(a: i16, b: i16, c: i16) -> i16;
```

## `vqrdmlshs`

```rust
/// Signed saturating rounding doubling multiply subtract returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmlshs_lane_s32)
// Stable since 1.62.0
#[target_feature(enable = "rdm")]
pub fn vqrdmlshs_lane_s32(a: i32, b: i32, c: int32x2_t, const LANE: i32) -> i32;

/// Signed saturating rounding doubling multiply subtract returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmlshs_laneq_s32)
// Stable since 1.62.0
#[target_feature(enable = "rdm")]
pub fn vqrdmlshs_laneq_s32(a: i32, b: i32, c: int32x4_t, const LANE: i32) -> i32;

/// Signed saturating rounding doubling multiply subtract returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmlshs_s32)
// Stable since 1.62.0
#[target_feature(enable = "rdm")]
pub fn vqrdmlshs_s32(a: i32, b: i32, c: i32) -> i32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L17468).
