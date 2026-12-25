# NEON `vaba` and `vabaq`: adding absolute differences to a vector

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vaba`

```rust
/// Absolute difference and accumulate (64-bit)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaba_s16)
#[target_feature(enable = "neon")]
pub fn vaba_s16(a: int16x4_t, b: int16x4_t, c: int16x4_t) -> int16x4_t;

/// Absolute difference and accumulate (64-bit)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaba_s32)
#[target_feature(enable = "neon")]
pub fn vaba_s32(a: int32x2_t, b: int32x2_t, c: int32x2_t) -> int32x2_t;

/// Absolute difference and accumulate (64-bit)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaba_s8)
#[target_feature(enable = "neon")]
pub fn vaba_s8(a: int8x8_t, b: int8x8_t, c: int8x8_t) -> int8x8_t;

/// Absolute difference and accumulate (64-bit)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaba_u16)
#[target_feature(enable = "neon")]
pub fn vaba_u16(a: uint16x4_t, b: uint16x4_t, c: uint16x4_t) -> uint16x4_t;

/// Absolute difference and accumulate (64-bit)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaba_u32)
#[target_feature(enable = "neon")]
pub fn vaba_u32(a: uint32x2_t, b: uint32x2_t, c: uint32x2_t) -> uint32x2_t;

/// Absolute difference and accumulate (64-bit)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaba_u8)
#[target_feature(enable = "neon")]
pub fn vaba_u8(a: uint8x8_t, b: uint8x8_t, c: uint8x8_t) -> uint8x8_t;

/// Absolute difference and accumulate (128-bit)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabaq_s16)
#[target_feature(enable = "neon")]
pub fn vabaq_s16(a: int16x8_t, b: int16x8_t, c: int16x8_t) -> int16x8_t;

/// Absolute difference and accumulate (128-bit)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabaq_s32)
#[target_feature(enable = "neon")]
pub fn vabaq_s32(a: int32x4_t, b: int32x4_t, c: int32x4_t) -> int32x4_t;
```

```rust
/// Absolute difference and accumulate (128-bit)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabaq_s8)
#[target_feature(enable = "neon")]
pub fn vabaq_s8(a: int8x16_t, b: int8x16_t, c: int8x16_t) -> int8x16_t;

/// Absolute difference and accumulate (128-bit)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabaq_u16)
#[target_feature(enable = "neon")]
pub fn vabaq_u16(a: uint16x8_t, b: uint16x8_t, c: uint16x8_t) -> uint16x8_t;

/// Absolute difference and accumulate (128-bit)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabaq_u32)
#[target_feature(enable = "neon")]
pub fn vabaq_u32(a: uint32x4_t, b: uint32x4_t, c: uint32x4_t) -> uint32x4_t;

/// Absolute difference and accumulate (128-bit)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabaq_u8)
#[target_feature(enable = "neon")]
pub fn vabaq_u8(a: uint8x16_t, b: uint8x16_t, c: uint8x16_t) -> uint8x16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L437).
