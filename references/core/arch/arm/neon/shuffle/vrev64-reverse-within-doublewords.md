# NEON `vrev64`: reversing lanes of a D register

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vrev64`

```rust
/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev64_f32)
#[target_feature(enable = "neon")]
pub fn vrev64_f32(a: float32x2_t) -> float32x2_t;

/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev64_p16)
#[target_feature(enable = "neon")]
pub fn vrev64_p16(a: poly16x4_t) -> poly16x4_t;

/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev64_p8)
#[target_feature(enable = "neon")]
pub fn vrev64_p8(a: poly8x8_t) -> poly8x8_t;

/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev64_s16)
#[target_feature(enable = "neon")]
pub fn vrev64_s16(a: int16x4_t) -> int16x4_t;

/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev64_s32)
#[target_feature(enable = "neon")]
pub fn vrev64_s32(a: int32x2_t) -> int32x2_t;

/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev64_s8)
#[target_feature(enable = "neon")]
pub fn vrev64_s8(a: int8x8_t) -> int8x8_t;

/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev64_u16)
#[target_feature(enable = "neon")]
pub fn vrev64_u16(a: uint16x4_t) -> uint16x4_t;

/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev64_u32)
#[target_feature(enable = "neon")]
pub fn vrev64_u32(a: uint32x2_t) -> uint32x2_t;
```

```rust
/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev64_u8)
#[target_feature(enable = "neon")]
pub fn vrev64_u8(a: uint8x8_t) -> uint8x8_t;

/// Reverse elements in 64-bit doublewords
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev64_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vrev64_f16(a: float16x4_t) -> float16x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L50081).
