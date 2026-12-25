# NEON `vmls_lane` and `vmls_laneq` for unsigned integers: multiply-subtract by a lane

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmls_lane`, `vmlsq_lane`, `vmls_laneq` and `vmlsq_laneq` for `u16`

```rust
/// Vector multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmls_lane_u16)
#[target_feature(enable = "neon")]
pub fn vmls_lane_u16(
    a: uint16x4_t,
    b: uint16x4_t,
    c: uint16x4_t,
    const LANE: i32,
) -> uint16x4_t;

/// Vector multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmls_laneq_u16)
#[target_feature(enable = "neon")]
pub fn vmls_laneq_u16(
    a: uint16x4_t,
    b: uint16x4_t,
    c: uint16x8_t,
    const LANE: i32,
) -> uint16x4_t;

/// Vector multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlsq_lane_u16)
#[target_feature(enable = "neon")]
pub fn vmlsq_lane_u16(
    a: uint16x8_t,
    b: uint16x8_t,
    c: uint16x4_t,
    const LANE: i32,
) -> uint16x8_t;

/// Vector multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlsq_laneq_u16)
#[target_feature(enable = "neon")]
pub fn vmlsq_laneq_u16(
    a: uint16x8_t,
    b: uint16x8_t,
    c: uint16x8_t,
    const LANE: i32,
) -> uint16x8_t;
```

## `vmls_lane`, `vmlsq_lane`, `vmls_laneq` and `vmlsq_laneq` for `u32`

```rust
/// Vector multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmls_lane_u32)
#[target_feature(enable = "neon")]
pub fn vmls_lane_u32(
    a: uint32x2_t,
    b: uint32x2_t,
    c: uint32x2_t,
    const LANE: i32,
) -> uint32x2_t;

/// Vector multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmls_laneq_u32)
#[target_feature(enable = "neon")]
pub fn vmls_laneq_u32(
    a: uint32x2_t,
    b: uint32x2_t,
    c: uint32x4_t,
    const LANE: i32,
) -> uint32x2_t;

/// Vector multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlsq_lane_u32)
#[target_feature(enable = "neon")]
pub fn vmlsq_lane_u32(
    a: uint32x4_t,
    b: uint32x4_t,
    c: uint32x2_t,
    const LANE: i32,
) -> uint32x4_t;

/// Vector multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlsq_laneq_u32)
#[target_feature(enable = "neon")]
pub fn vmlsq_laneq_u32(
    a: uint32x4_t,
    b: uint32x4_t,
    c: uint32x4_t,
    const LANE: i32,
) -> uint32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L30292).
