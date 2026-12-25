# NEON `vceqq`: equality of 128-bit vectors

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vceq`

```rust
/// Floating-point compare equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vceqq_f16(a: float16x8_t, b: float16x8_t) -> uint16x8_t;

/// Floating-point compare equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqq_f32)
#[target_feature(enable = "neon")]
pub fn vceqq_f32(a: float32x4_t, b: float32x4_t) -> uint32x4_t;

/// Compare bitwise Equal (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqq_s8)
#[target_feature(enable = "neon")]
pub fn vceqq_s8(a: int8x16_t, b: int8x16_t) -> uint8x16_t;

/// Compare bitwise Equal (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqq_s16)
#[target_feature(enable = "neon")]
pub fn vceqq_s16(a: int16x8_t, b: int16x8_t) -> uint16x8_t;

/// Compare bitwise Equal (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqq_s32)
#[target_feature(enable = "neon")]
pub fn vceqq_s32(a: int32x4_t, b: int32x4_t) -> uint32x4_t;

/// Compare bitwise Equal (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqq_u8)
#[target_feature(enable = "neon")]
pub fn vceqq_u8(a: uint8x16_t, b: uint8x16_t) -> uint8x16_t;

/// Compare bitwise Equal (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqq_u16)
#[target_feature(enable = "neon")]
pub fn vceqq_u16(a: uint16x8_t, b: uint16x8_t) -> uint16x8_t;

/// Compare bitwise Equal (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqq_u32)
#[target_feature(enable = "neon")]
pub fn vceqq_u32(a: uint32x4_t, b: uint32x4_t) -> uint32x4_t;
```

```rust
/// Compare bitwise Equal (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqq_p8)
#[target_feature(enable = "neon")]
pub fn vceqq_p8(a: poly8x16_t, b: poly8x16_t) -> uint8x16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L5207).
