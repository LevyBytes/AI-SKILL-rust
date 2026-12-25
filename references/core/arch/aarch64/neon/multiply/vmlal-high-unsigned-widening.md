# AArch64 NEON `vmlal_high`, `vmlal_high_n` and `vmlal_high_lane` for unsigned integers: widening multiply-accumulate of the upper half

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmlal_high`

```rust
/// Multiply-add long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlal_high_lane_u16)
#[target_feature(enable = "neon")]
pub fn vmlal_high_lane_u16(
    a: uint32x4_t,
    b: uint16x8_t,
    c: uint16x4_t,
    const LANE: i32,
) -> uint32x4_t;

/// Multiply-add long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlal_high_laneq_u16)
#[target_feature(enable = "neon")]
pub fn vmlal_high_laneq_u16(
    a: uint32x4_t,
    b: uint16x8_t,
    c: uint16x8_t,
    const LANE: i32,
) -> uint32x4_t;

/// Multiply-add long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlal_high_lane_u32)
#[target_feature(enable = "neon")]
pub fn vmlal_high_lane_u32(
    a: uint64x2_t,
    b: uint32x4_t,
    c: uint32x2_t,
    const LANE: i32,
) -> uint64x2_t;

/// Multiply-add long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlal_high_laneq_u32)
#[target_feature(enable = "neon")]
pub fn vmlal_high_laneq_u32(
    a: uint64x2_t,
    b: uint32x4_t,
    c: uint32x4_t,
    const LANE: i32,
) -> uint64x2_t;
```

```rust
/// Multiply-add long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlal_high_n_u16)
#[target_feature(enable = "neon")]
pub fn vmlal_high_n_u16(a: uint32x4_t, b: uint16x8_t, c: u16) -> uint32x4_t;

/// Multiply-add long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlal_high_n_u32)
#[target_feature(enable = "neon")]
pub fn vmlal_high_n_u32(a: uint64x2_t, b: uint32x4_t, c: u32) -> uint64x2_t;

/// Unsigned multiply-add long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlal_high_u8)
#[target_feature(enable = "neon")]
pub fn vmlal_high_u8(a: uint16x8_t, b: uint8x16_t, c: uint8x16_t) -> uint16x8_t;

/// Unsigned multiply-add long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlal_high_u16)
#[target_feature(enable = "neon")]
pub fn vmlal_high_u16(a: uint32x4_t, b: uint16x8_t, c: uint16x8_t) -> uint32x4_t;

/// Unsigned multiply-add long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlal_high_u32)
#[target_feature(enable = "neon")]
pub fn vmlal_high_u32(a: uint64x2_t, b: uint32x4_t, c: uint32x4_t) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L12863).
