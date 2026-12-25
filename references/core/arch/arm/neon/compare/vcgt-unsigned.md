# NEON `vcgt` and `vcgtq` for unsigned integers: greater than

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcgt`

```rust
/// Compare unsigned greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgt_u8)
#[target_feature(enable = "neon")]
pub fn vcgt_u8(a: uint8x8_t, b: uint8x8_t) -> uint8x8_t;

/// Compare unsigned greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgtq_u8)
#[target_feature(enable = "neon")]
pub fn vcgtq_u8(a: uint8x16_t, b: uint8x16_t) -> uint8x16_t;

/// Compare unsigned greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgt_u16)
#[target_feature(enable = "neon")]
pub fn vcgt_u16(a: uint16x4_t, b: uint16x4_t) -> uint16x4_t;

/// Compare unsigned greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgtq_u16)
#[target_feature(enable = "neon")]
pub fn vcgtq_u16(a: uint16x8_t, b: uint16x8_t) -> uint16x8_t;

/// Compare unsigned greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgt_u32)
#[target_feature(enable = "neon")]
pub fn vcgt_u32(a: uint32x2_t, b: uint32x2_t) -> uint32x2_t;

/// Compare unsigned greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgtq_u32)
#[target_feature(enable = "neon")]
pub fn vcgtq_u32(a: uint32x4_t, b: uint32x4_t) -> uint32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L6160).
