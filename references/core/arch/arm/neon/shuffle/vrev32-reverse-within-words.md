# NEON `vrev32` and `vrev32q`: reversing bytes or halfwords within 32 bits

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vrev32`

```rust
/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev32_p16)
#[target_feature(enable = "neon")]
pub fn vrev32_p16(a: poly16x4_t) -> poly16x4_t;

/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev32_p8)
#[target_feature(enable = "neon")]
pub fn vrev32_p8(a: poly8x8_t) -> poly8x8_t;

/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev32_s16)
#[target_feature(enable = "neon")]
pub fn vrev32_s16(a: int16x4_t) -> int16x4_t;

/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev32_s8)
#[target_feature(enable = "neon")]
pub fn vrev32_s8(a: int8x8_t) -> int8x8_t;

/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev32_u16)
#[target_feature(enable = "neon")]
pub fn vrev32_u16(a: uint16x4_t) -> uint16x4_t;

/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev32_u8)
#[target_feature(enable = "neon")]
pub fn vrev32_u8(a: uint8x8_t) -> uint8x8_t;
```

## `vrev32q`

```rust
/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev32q_p16)
#[target_feature(enable = "neon")]
pub fn vrev32q_p16(a: poly16x8_t) -> poly16x8_t;

/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev32q_p8)
#[target_feature(enable = "neon")]
pub fn vrev32q_p8(a: poly8x16_t) -> poly8x16_t;

/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev32q_s16)
#[target_feature(enable = "neon")]
pub fn vrev32q_s16(a: int16x8_t) -> int16x8_t;

/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev32q_s8)
#[target_feature(enable = "neon")]
pub fn vrev32q_s8(a: int8x16_t) -> int8x16_t;

/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev32q_u16)
#[target_feature(enable = "neon")]
pub fn vrev32q_u16(a: uint16x8_t) -> uint16x8_t;

/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev32q_u8)
#[target_feature(enable = "neon")]
pub fn vrev32q_u8(a: uint8x16_t) -> uint8x16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L49487).
