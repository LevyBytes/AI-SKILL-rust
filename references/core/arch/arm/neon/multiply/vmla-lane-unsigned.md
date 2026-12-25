# NEON `vmla_lane` and `vmla_laneq` for unsigned integers: multiply-accumulate by a lane

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmla_lane`, `vmlaq_lane`, `vmla_laneq` and `vmlaq_laneq` for `u16`

```rust
/// Vector multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmla_lane_u16)
#[target_feature(enable = "neon")]
pub fn vmla_lane_u16(
    a: uint16x4_t,
    b: uint16x4_t,
    c: uint16x4_t,
    const LANE: i32,
) -> uint16x4_t;

/// Vector multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmla_laneq_u16)
#[target_feature(enable = "neon")]
pub fn vmla_laneq_u16(
    a: uint16x4_t,
    b: uint16x4_t,
    c: uint16x8_t,
    const LANE: i32,
) -> uint16x4_t;

/// Vector multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlaq_lane_u16)
#[target_feature(enable = "neon")]
pub fn vmlaq_lane_u16(
    a: uint16x8_t,
    b: uint16x8_t,
    c: uint16x4_t,
    const LANE: i32,
) -> uint16x8_t;

/// Vector multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlaq_laneq_u16)
#[target_feature(enable = "neon")]
pub fn vmlaq_laneq_u16(
    a: uint16x8_t,
    b: uint16x8_t,
    c: uint16x8_t,
    const LANE: i32,
) -> uint16x8_t;
```

## `vmla_lane`, `vmlaq_lane`, `vmla_laneq` and `vmlaq_laneq` for `u32`

```rust
/// Vector multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmla_lane_u32)
#[target_feature(enable = "neon")]
pub fn vmla_lane_u32(
    a: uint32x2_t,
    b: uint32x2_t,
    c: uint32x2_t,
    const LANE: i32,
) -> uint32x2_t;

/// Vector multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmla_laneq_u32)
#[target_feature(enable = "neon")]
pub fn vmla_laneq_u32(
    a: uint32x2_t,
    b: uint32x2_t,
    c: uint32x4_t,
    const LANE: i32,
) -> uint32x2_t;

/// Vector multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlaq_lane_u32)
#[target_feature(enable = "neon")]
pub fn vmlaq_lane_u32(
    a: uint32x4_t,
    b: uint32x4_t,
    c: uint32x2_t,
    const LANE: i32,
) -> uint32x4_t;

/// Vector multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlaq_laneq_u32)
#[target_feature(enable = "neon")]
pub fn vmlaq_laneq_u32(
    a: uint32x4_t,
    b: uint32x4_t,
    c: uint32x4_t,
    const LANE: i32,
) -> uint32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L28918).
