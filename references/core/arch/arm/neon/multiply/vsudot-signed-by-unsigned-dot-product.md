# NEON `vsudot_lane` and `vsudot_laneq`: dot product of signed bytes and an unsigned lane

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vsudot`

```rust
/// Dot product index form with signed and unsigned integers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsudot_lane_s32)
// Nightly-only: `stdarch_neon_i8mm`
#[target_feature(enable = "neon,i8mm")]
pub fn vsudot_lane_s32(
    a: int32x2_t,
    b: int8x8_t,
    c: uint8x8_t,
    const LANE: i32,
) -> int32x2_t;

/// Dot product index form with signed and unsigned integers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsudotq_lane_s32)
// Nightly-only: `stdarch_neon_i8mm`
#[target_feature(enable = "neon,i8mm")]
pub fn vsudotq_lane_s32(
    a: int32x4_t,
    b: int8x16_t,
    c: uint8x8_t,
    const LANE: i32,
) -> int32x4_t;

/// Dot product index form with signed and unsigned integers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsudot_laneq_s32)
// Nightly-only: `stdarch_neon_i8mm`
#[target_feature(enable = "neon,i8mm")]
pub fn vsudot_laneq_s32(
    a: int32x2_t,
    b: int8x8_t,
    c: uint8x16_t,
    const LANE: i32,
) -> int32x2_t;
```

```rust
/// Dot product index form with signed and unsigned integers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsudotq_laneq_s32)
// Nightly-only: `stdarch_neon_i8mm`
#[target_feature(enable = "neon,i8mm")]
pub fn vsudotq_laneq_s32(
    a: int32x4_t,
    b: int8x16_t,
    c: uint8x16_t,
    const LANE: i32,
) -> int32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L65928).
