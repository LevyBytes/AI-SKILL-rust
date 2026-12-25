# NEON `vusdot` and `vusdot_lane`: dot product of unsigned and signed bytes

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vusdot`

```rust
/// Dot product index form with unsigned and signed integers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vusdot_lane_s32)
// Nightly-only: `stdarch_neon_i8mm`
#[target_feature(enable = "neon,i8mm")]
pub fn vusdot_lane_s32(
    a: int32x2_t,
    b: uint8x8_t,
    c: int8x8_t,
    const LANE: i32,
) -> int32x2_t;

/// Dot product index form with unsigned and signed integers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vusdotq_lane_s32)
// Nightly-only: `stdarch_neon_i8mm`
#[target_feature(enable = "neon,i8mm")]
pub fn vusdotq_lane_s32(
    a: int32x4_t,
    b: uint8x16_t,
    c: int8x8_t,
    const LANE: i32,
) -> int32x4_t;

/// Dot product index form with unsigned and signed integers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vusdot_laneq_s32)
// Nightly-only: `stdarch_neon_i8mm`
#[target_feature(enable = "neon,i8mm")]
pub fn vusdot_laneq_s32(
    a: int32x2_t,
    b: uint8x8_t,
    c: int8x16_t,
    const LANE: i32,
) -> int32x2_t;
```

```rust
/// Dot product index form with unsigned and signed integers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vusdotq_laneq_s32)
// Nightly-only: `stdarch_neon_i8mm`
#[target_feature(enable = "neon,i8mm")]
pub fn vusdotq_laneq_s32(
    a: int32x4_t,
    b: uint8x16_t,
    c: int8x16_t,
    const LANE: i32,
) -> int32x4_t;

/// Dot product vector form with unsigned and signed integers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vusdot_s32)
// Nightly-only: `stdarch_neon_i8mm`
#[target_feature(enable = "neon,i8mm")]
pub fn vusdot_s32(a: int32x2_t, b: uint8x8_t, c: int8x8_t) -> int32x2_t;

/// Dot product vector form with unsigned and signed integers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vusdotq_s32)
// Nightly-only: `stdarch_neon_i8mm`
#[target_feature(enable = "neon,i8mm")]
pub fn vusdotq_s32(a: int32x4_t, b: uint8x16_t, c: int8x16_t) -> int32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L68299).
