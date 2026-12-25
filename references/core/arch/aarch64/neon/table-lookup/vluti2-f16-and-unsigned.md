# AArch64 NEON `vluti2_lane` and `vluti2_laneq` for `f16`, `u8` and `u16`: table read with 2-bit indices

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vluti2`

```rust
/// Lookup table read with 2-bit indices
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vluti2_lane_f16)
/// ## Safety
///   * Neon intrinsic unsafe
// Nightly-only: `stdarch_neon_feat_lut`
#[target_feature(enable = "neon,lut")]
pub unsafe fn vluti2_lane_f16(
    a: float16x4_t,
    b: uint8x8_t,
    const INDEX: i32,
) -> float16x8_t;

/// Lookup table read with 2-bit indices
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vluti2_laneq_f16)
/// ## Safety
///   * Neon intrinsic unsafe
// Nightly-only: `stdarch_neon_feat_lut`
#[target_feature(enable = "neon,lut")]
pub unsafe fn vluti2_laneq_f16(
    a: float16x4_t,
    b: uint8x16_t,
    const INDEX: i32,
) -> float16x8_t;

/// Lookup table read with 2-bit indices
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vluti2_lane_u8)
/// ## Safety
///   * Neon intrinsic unsafe
// Nightly-only: `stdarch_neon_feat_lut`
#[target_feature(enable = "neon,lut")]
pub unsafe fn vluti2_lane_u8(a: uint8x8_t, b: uint8x8_t, const INDEX: i32) -> uint8x16_t;

/// Lookup table read with 2-bit indices
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vluti2_lane_u16)
/// ## Safety
///   * Neon intrinsic unsafe
// Nightly-only: `stdarch_neon_feat_lut`
#[target_feature(enable = "neon,lut")]
pub unsafe fn vluti2_lane_u16(a: uint16x4_t, b: uint8x8_t, const INDEX: i32) -> uint16x8_t;
```

```rust
/// Lookup table read with 2-bit indices
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vluti2_laneq_u8)
/// ## Safety
///   * Neon intrinsic unsafe
// Nightly-only: `stdarch_neon_feat_lut`
#[target_feature(enable = "neon,lut")]
pub unsafe fn vluti2_laneq_u8(a: uint8x8_t, b: uint8x16_t, const INDEX: i32) -> uint8x16_t;

/// Lookup table read with 2-bit indices
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vluti2_laneq_u16)
/// ## Safety
///   * Neon intrinsic unsafe
// Nightly-only: `stdarch_neon_feat_lut`
#[target_feature(enable = "neon,lut")]
pub unsafe fn vluti2_laneq_u16(
    a: uint16x4_t,
    b: uint8x16_t,
    const INDEX: i32,
) -> uint16x8_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L11422).
