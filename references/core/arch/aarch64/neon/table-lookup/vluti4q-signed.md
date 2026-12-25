# AArch64 NEON `vluti4q_lane` and `vluti4q_laneq` for `s8` and `s16`: table read with 4-bit indices

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vluti4q`

```rust
/// Lookup table read with 4-bit indices
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vluti4q_lane_s16_x2)
/// ## Safety
///   * Neon intrinsic unsafe
// Nightly-only: `stdarch_neon_feat_lut`
#[target_feature(enable = "neon,lut")]
pub unsafe fn vluti4q_lane_s16_x2(
    a: int16x8x2_t,
    b: uint8x8_t,
    const LANE: i32,
) -> int16x8_t;

/// Lookup table read with 4-bit indices
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vluti4q_lane_s8)
/// ## Safety
///   * Neon intrinsic unsafe
// Nightly-only: `stdarch_neon_feat_lut`
#[target_feature(enable = "neon,lut")]
pub unsafe fn vluti4q_lane_s8(a: int8x16_t, b: uint8x8_t, const LANE: i32) -> int8x16_t;

/// Lookup table read with 4-bit indices
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vluti4q_laneq_s16_x2)
/// ## Safety
///   * Neon intrinsic unsafe
// Nightly-only: `stdarch_neon_feat_lut`
#[target_feature(enable = "neon,lut")]
pub unsafe fn vluti4q_laneq_s16_x2(
    a: int16x8x2_t,
    b: uint8x16_t,
    const LANE: i32,
) -> int16x8_t;

/// Lookup table read with 4-bit indices
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vluti4q_laneq_s8)
/// ## Safety
///   * Neon intrinsic unsafe
// Nightly-only: `stdarch_neon_feat_lut`
#[target_feature(enable = "neon,lut")]
pub unsafe fn vluti4q_laneq_s8(a: int8x16_t, b: uint8x16_t, const LANE: i32) -> int8x16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L11881).
