# NEON `vrev64q`: reversing lanes within each half of a Q register

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vrev64q`

```rust
/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev64q_f32)
#[target_feature(enable = "neon")]
pub fn vrev64q_f32(a: float32x4_t) -> float32x4_t;

/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev64q_p16)
#[target_feature(enable = "neon")]
pub fn vrev64q_p16(a: poly16x8_t) -> poly16x8_t;

/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev64q_p8)
#[target_feature(enable = "neon")]
pub fn vrev64q_p8(a: poly8x16_t) -> poly8x16_t;

/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev64q_s16)
#[target_feature(enable = "neon")]
pub fn vrev64q_s16(a: int16x8_t) -> int16x8_t;

/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev64q_s32)
#[target_feature(enable = "neon")]
pub fn vrev64q_s32(a: int32x4_t) -> int32x4_t;

/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev64q_s8)
#[target_feature(enable = "neon")]
pub fn vrev64q_s8(a: int8x16_t) -> int8x16_t;

/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev64q_u16)
#[target_feature(enable = "neon")]
pub fn vrev64q_u16(a: uint16x8_t) -> uint16x8_t;

/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev64q_u32)
#[target_feature(enable = "neon")]
pub fn vrev64q_u32(a: uint32x4_t) -> uint32x4_t;
```

```rust
/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev64q_u8)
#[target_feature(enable = "neon")]
pub fn vrev64q_u8(a: uint8x16_t) -> uint8x16_t;

/// Reverse elements in 64-bit doublewords
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev64q_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vrev64q_f16(a: float16x8_t) -> float16x8_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L50513).
