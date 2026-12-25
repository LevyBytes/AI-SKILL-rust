# NEON `vqshl` and `vqshl_n` for unsigned 8- to 32-bit lanes: saturating shift left

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqshl`

```rust
/// Unsigned saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshl_n_u8)
#[target_feature(enable = "neon")]
pub fn vqshl_n_u8(a: uint8x8_t, const N: i32) -> uint8x8_t;

/// Unsigned saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshlq_n_u8)
#[target_feature(enable = "neon")]
pub fn vqshlq_n_u8(a: uint8x16_t, const N: i32) -> uint8x16_t;

/// Unsigned saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshl_u8)
#[target_feature(enable = "neon")]
pub fn vqshl_u8(a: uint8x8_t, b: int8x8_t) -> uint8x8_t;

/// Unsigned saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshlq_u8)
#[target_feature(enable = "neon")]
pub fn vqshlq_u8(a: uint8x16_t, b: int8x16_t) -> uint8x16_t;

/// Unsigned saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshl_n_u16)
#[target_feature(enable = "neon")]
pub fn vqshl_n_u16(a: uint16x4_t, const N: i32) -> uint16x4_t;

/// Unsigned saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshlq_n_u16)
#[target_feature(enable = "neon")]
pub fn vqshlq_n_u16(a: uint16x8_t, const N: i32) -> uint16x8_t;

/// Unsigned saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshl_u16)
#[target_feature(enable = "neon")]
pub fn vqshl_u16(a: uint16x4_t, b: int16x4_t) -> uint16x4_t;

/// Unsigned saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshlq_u16)
#[target_feature(enable = "neon")]
pub fn vqshlq_u16(a: uint16x8_t, b: int16x8_t) -> uint16x8_t;
```

```rust
/// Unsigned saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshl_n_u32)
#[target_feature(enable = "neon")]
pub fn vqshl_n_u32(a: uint32x2_t, const N: i32) -> uint32x2_t;

/// Unsigned saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshlq_n_u32)
#[target_feature(enable = "neon")]
pub fn vqshlq_n_u32(a: uint32x4_t, const N: i32) -> uint32x4_t;

/// Unsigned saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshl_u32)
#[target_feature(enable = "neon")]
pub fn vqshl_u32(a: uint32x2_t, b: int32x2_t) -> uint32x2_t;

/// Unsigned saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshlq_u32)
#[target_feature(enable = "neon")]
pub fn vqshlq_u32(a: uint32x4_t, b: int32x4_t) -> uint32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L40100).
