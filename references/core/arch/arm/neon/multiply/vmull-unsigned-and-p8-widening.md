# NEON `vmull`, `vmull_n` and `vmull_lane` for unsigned integers, and `vmull_p8`: widening multiply

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmull`

```rust
/// Vector long multiply by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_lane_u16)
#[target_feature(enable = "neon")]
pub fn vmull_lane_u16(a: uint16x4_t, b: uint16x4_t, const LANE: i32) -> uint32x4_t;

/// Vector long multiply by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_laneq_u16)
#[target_feature(enable = "neon")]
pub fn vmull_laneq_u16(a: uint16x4_t, b: uint16x8_t, const LANE: i32) -> uint32x4_t;

/// Vector long multiply by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_lane_u32)
#[target_feature(enable = "neon")]
pub fn vmull_lane_u32(a: uint32x2_t, b: uint32x2_t, const LANE: i32) -> uint64x2_t;

/// Vector long multiply by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_laneq_u32)
#[target_feature(enable = "neon")]
pub fn vmull_laneq_u32(a: uint32x2_t, b: uint32x4_t, const LANE: i32) -> uint64x2_t;

/// Vector long multiply with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_n_u16)
#[target_feature(enable = "neon")]
pub fn vmull_n_u16(a: uint16x4_t, b: u16) -> uint32x4_t;

/// Vector long multiply with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_n_u32)
#[target_feature(enable = "neon")]
pub fn vmull_n_u32(a: uint32x2_t, b: u32) -> uint64x2_t;

/// Unsigned multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_u8)
#[target_feature(enable = "neon")]
pub fn vmull_u8(a: uint8x8_t, b: uint8x8_t) -> uint16x8_t;

/// Unsigned multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_u16)
#[target_feature(enable = "neon")]
pub fn vmull_u16(a: uint16x4_t, b: uint16x4_t) -> uint32x4_t;
```

```rust
/// Unsigned multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_u32)
#[target_feature(enable = "neon")]
pub fn vmull_u32(a: uint32x2_t, b: uint32x2_t) -> uint64x2_t;

/// Polynomial multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_p8)
#[target_feature(enable = "neon")]
pub fn vmull_p8(a: poly8x8_t, b: poly8x8_t) -> poly16x8_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L33533).
