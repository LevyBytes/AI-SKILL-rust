# NEON `vmlsl`, `vmlsl_n` and `vmlsl_lane` for unsigned integers: widening multiply-subtract

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmlsl`

```rust
/// Vector widening multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlsl_lane_u16)
#[target_feature(enable = "neon")]
pub fn vmlsl_lane_u16(
    a: uint32x4_t,
    b: uint16x4_t,
    c: uint16x4_t,
    const LANE: i32,
) -> uint32x4_t;

/// Vector widening multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlsl_laneq_u16)
#[target_feature(enable = "neon")]
pub fn vmlsl_laneq_u16(
    a: uint32x4_t,
    b: uint16x4_t,
    c: uint16x8_t,
    const LANE: i32,
) -> uint32x4_t;

/// Vector widening multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlsl_lane_u32)
#[target_feature(enable = "neon")]
pub fn vmlsl_lane_u32(
    a: uint64x2_t,
    b: uint32x2_t,
    c: uint32x2_t,
    const LANE: i32,
) -> uint64x2_t;

/// Vector widening multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlsl_laneq_u32)
#[target_feature(enable = "neon")]
pub fn vmlsl_laneq_u32(
    a: uint64x2_t,
    b: uint32x2_t,
    c: uint32x4_t,
    const LANE: i32,
) -> uint64x2_t;
```

```rust
/// Vector widening multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlsl_n_u16)
#[target_feature(enable = "neon")]
pub fn vmlsl_n_u16(a: uint32x4_t, b: uint16x4_t, c: u16) -> uint32x4_t;

/// Vector widening multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlsl_n_u32)
#[target_feature(enable = "neon")]
pub fn vmlsl_n_u32(a: uint64x2_t, b: uint32x2_t, c: u32) -> uint64x2_t;

/// Unsigned multiply-subtract long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlsl_u8)
#[target_feature(enable = "neon")]
pub fn vmlsl_u8(a: uint16x8_t, b: uint8x8_t, c: uint8x8_t) -> uint16x8_t;

/// Unsigned multiply-subtract long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlsl_u16)
#[target_feature(enable = "neon")]
pub fn vmlsl_u16(a: uint32x4_t, b: uint16x4_t, c: uint16x4_t) -> uint32x4_t;

/// Unsigned multiply-subtract long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlsl_u32)
#[target_feature(enable = "neon")]
pub fn vmlsl_u32(a: uint64x2_t, b: uint32x2_t, c: uint32x2_t) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L31191).
