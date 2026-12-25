# AArch64 NEON `vmull_high`, `vmull_high_n` and `vmull_high_lane` for unsigned integers, `vmull_high_p8` and `vmull_high_p64`: widening multiply of upper halves

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmull_high`

```rust
/// Multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_high_lane_u16)
#[target_feature(enable = "neon")]
pub fn vmull_high_lane_u16(a: uint16x8_t, b: uint16x4_t, const LANE: i32) -> uint32x4_t;

/// Multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_high_laneq_u16)
#[target_feature(enable = "neon")]
pub fn vmull_high_laneq_u16(a: uint16x8_t, b: uint16x8_t, const LANE: i32) -> uint32x4_t;

/// Multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_high_lane_u32)
#[target_feature(enable = "neon")]
pub fn vmull_high_lane_u32(a: uint32x4_t, b: uint32x2_t, const LANE: i32) -> uint64x2_t;

/// Multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_high_laneq_u32)
#[target_feature(enable = "neon")]
pub fn vmull_high_laneq_u32(a: uint32x4_t, b: uint32x4_t, const LANE: i32) -> uint64x2_t;

/// Multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_high_n_u16)
#[target_feature(enable = "neon")]
pub fn vmull_high_n_u16(a: uint16x8_t, b: u16) -> uint32x4_t;

/// Multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_high_n_u32)
#[target_feature(enable = "neon")]
pub fn vmull_high_n_u32(a: uint32x4_t, b: u32) -> uint64x2_t;

/// Unsigned multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_high_u8)
#[target_feature(enable = "neon")]
pub fn vmull_high_u8(a: uint8x16_t, b: uint8x16_t) -> uint16x8_t;

/// Unsigned multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_high_u16)
#[target_feature(enable = "neon")]
pub fn vmull_high_u16(a: uint16x8_t, b: uint16x8_t) -> uint32x4_t;
```

```rust
/// Unsigned multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_high_u32)
#[target_feature(enable = "neon")]
pub fn vmull_high_u32(a: uint32x4_t, b: uint32x4_t) -> uint64x2_t;

/// Polynomial multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_high_p64)
#[target_feature(enable = "neon,aes")]
pub fn vmull_high_p64(a: poly64x2_t, b: poly64x2_t) -> u128;

/// Polynomial multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_high_p8)
#[target_feature(enable = "neon")]
pub fn vmull_high_p8(a: poly8x16_t, b: poly8x16_t) -> poly16x8_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L13545).
