# NEON `vdot` and `vdot_lane` for signed bytes: dot product

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vdot`

```rust
/// Dot product arithmetic (indexed)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdot_lane_s32)
// Stable since 1.98.0
#[target_feature(enable = "neon,dotprod")]
pub fn vdot_lane_s32(a: int32x2_t, b: int8x8_t, c: int8x8_t, const LANE: i32) -> int32x2_t;

/// Dot product arithmetic (indexed)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdotq_lane_s32)
// Stable since 1.98.0
#[target_feature(enable = "neon,dotprod")]
pub fn vdotq_lane_s32(
    a: int32x4_t,
    b: int8x16_t,
    c: int8x8_t,
    const LANE: i32,
) -> int32x4_t;

/// Dot product arithmetic (indexed)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdot_laneq_s32)
// Stable since 1.98.0
#[target_feature(enable = "neon,dotprod")]
pub fn vdot_laneq_s32(
    a: int32x2_t,
    b: int8x8_t,
    c: int8x16_t,
    const LANE: i32,
) -> int32x2_t;

/// Dot product arithmetic (indexed)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdotq_laneq_s32)
// Stable since 1.98.0
#[target_feature(enable = "neon,dotprod")]
pub fn vdotq_laneq_s32(
    a: int32x4_t,
    b: int8x16_t,
    c: int8x16_t,
    const LANE: i32,
) -> int32x4_t;
```

```rust
/// Dot product arithmetic (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdot_s32)
// Stable since 1.98.0
#[target_feature(enable = "neon,dotprod")]
pub fn vdot_s32(a: int32x2_t, b: int8x8_t, c: int8x8_t) -> int32x2_t;

/// Dot product arithmetic (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdotq_s32)
// Stable since 1.98.0
#[target_feature(enable = "neon,dotprod")]
pub fn vdotq_s32(a: int32x4_t, b: int8x16_t, c: int8x16_t) -> int32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L9606).
