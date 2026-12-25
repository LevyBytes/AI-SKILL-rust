# NEON `vmlal`, `vmlal_n` and `vmlal_lane` for unsigned integers: widening multiply-accumulate

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmlal`

```rust
/// Vector widening multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlal_lane_u16)
#[target_feature(enable = "neon")]
pub fn vmlal_lane_u16(
    a: uint32x4_t,
    b: uint16x4_t,
    c: uint16x4_t,
    const LANE: i32,
) -> uint32x4_t;

/// Vector widening multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlal_laneq_u16)
#[target_feature(enable = "neon")]
pub fn vmlal_laneq_u16(
    a: uint32x4_t,
    b: uint16x4_t,
    c: uint16x8_t,
    const LANE: i32,
) -> uint32x4_t;

/// Vector widening multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlal_lane_u32)
#[target_feature(enable = "neon")]
pub fn vmlal_lane_u32(
    a: uint64x2_t,
    b: uint32x2_t,
    c: uint32x2_t,
    const LANE: i32,
) -> uint64x2_t;

/// Vector widening multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlal_laneq_u32)
#[target_feature(enable = "neon")]
pub fn vmlal_laneq_u32(
    a: uint64x2_t,
    b: uint32x2_t,
    c: uint32x4_t,
    const LANE: i32,
) -> uint64x2_t;
```

```rust
/// Vector widening multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlal_n_u16)
#[target_feature(enable = "neon")]
pub fn vmlal_n_u16(a: uint32x4_t, b: uint16x4_t, c: u16) -> uint32x4_t;

/// Vector widening multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlal_n_u32)
#[target_feature(enable = "neon")]
pub fn vmlal_n_u32(a: uint64x2_t, b: uint32x2_t, c: u32) -> uint64x2_t;

/// Unsigned multiply-add long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlal_u8)
#[target_feature(enable = "neon")]
pub fn vmlal_u8(a: uint16x8_t, b: uint8x8_t, c: uint8x8_t) -> uint16x8_t;

/// Unsigned multiply-add long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlal_u16)
#[target_feature(enable = "neon")]
pub fn vmlal_u16(a: uint32x4_t, b: uint16x4_t, c: uint16x4_t) -> uint32x4_t;

/// Unsigned multiply-add long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlal_u32)
#[target_feature(enable = "neon")]
pub fn vmlal_u32(a: uint64x2_t, b: uint32x2_t, c: uint32x2_t) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L29817).
