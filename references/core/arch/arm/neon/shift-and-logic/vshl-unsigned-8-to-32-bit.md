# NEON `vshl` and `vshl_n` for unsigned 8- to 32-bit lanes: shift left

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vshl`

```rust
/// Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshl_n_u8)
#[target_feature(enable = "neon")]
pub fn vshl_n_u8(a: uint8x8_t, const N: i32) -> uint8x8_t;

/// Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshlq_n_u8)
#[target_feature(enable = "neon")]
pub fn vshlq_n_u8(a: uint8x16_t, const N: i32) -> uint8x16_t;

/// Unsigned Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshl_u8)
#[target_feature(enable = "neon")]
pub fn vshl_u8(a: uint8x8_t, b: int8x8_t) -> uint8x8_t;

/// Unsigned Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshlq_u8)
#[target_feature(enable = "neon")]
pub fn vshlq_u8(a: uint8x16_t, b: int8x16_t) -> uint8x16_t;

/// Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshl_n_u16)
#[target_feature(enable = "neon")]
pub fn vshl_n_u16(a: uint16x4_t, const N: i32) -> uint16x4_t;

/// Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshlq_n_u16)
#[target_feature(enable = "neon")]
pub fn vshlq_n_u16(a: uint16x8_t, const N: i32) -> uint16x8_t;

/// Unsigned Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshl_u16)
#[target_feature(enable = "neon")]
pub fn vshl_u16(a: uint16x4_t, b: int16x4_t) -> uint16x4_t;

/// Unsigned Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshlq_u16)
#[target_feature(enable = "neon")]
pub fn vshlq_u16(a: uint16x8_t, b: int16x8_t) -> uint16x8_t;
```

```rust
/// Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshl_n_u32)
#[target_feature(enable = "neon")]
pub fn vshl_n_u32(a: uint32x2_t, const N: i32) -> uint32x2_t;

/// Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshlq_n_u32)
#[target_feature(enable = "neon")]
pub fn vshlq_n_u32(a: uint32x4_t, const N: i32) -> uint32x4_t;

/// Unsigned Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshl_u32)
#[target_feature(enable = "neon")]
pub fn vshl_u32(a: uint32x2_t, b: int32x2_t) -> uint32x2_t;

/// Unsigned Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshlq_u32)
#[target_feature(enable = "neon")]
pub fn vshlq_u32(a: uint32x4_t, b: int32x4_t) -> uint32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L55567).
