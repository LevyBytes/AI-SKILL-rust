# NEON `vmin` and `vminq` for unsigned integers: minimum

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmin`

```rust
/// Minimum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmin_u8)
#[target_feature(enable = "neon")]
pub fn vmin_u8(a: uint8x8_t, b: uint8x8_t) -> uint8x8_t;

/// Minimum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminq_u8)
#[target_feature(enable = "neon")]
pub fn vminq_u8(a: uint8x16_t, b: uint8x16_t) -> uint8x16_t;

/// Minimum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmin_u16)
#[target_feature(enable = "neon")]
pub fn vmin_u16(a: uint16x4_t, b: uint16x4_t) -> uint16x4_t;

/// Minimum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminq_u16)
#[target_feature(enable = "neon")]
pub fn vminq_u16(a: uint16x8_t, b: uint16x8_t) -> uint16x8_t;

/// Minimum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmin_u32)
#[target_feature(enable = "neon")]
pub fn vmin_u32(a: uint32x2_t, b: uint32x2_t) -> uint32x2_t;

/// Minimum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminq_u32)
#[target_feature(enable = "neon")]
pub fn vminq_u32(a: uint32x4_t, b: uint32x4_t) -> uint32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L28482).
