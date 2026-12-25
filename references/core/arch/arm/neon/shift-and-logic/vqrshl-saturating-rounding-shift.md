# NEON `vqrshl` and `vqrshlq`: saturating rounding shift left by a vector

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqrshl` and `vqrshlq` for `s8`, `s16`, `s32` and `s64`

```rust
/// Signed saturating rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshl_s8)
#[target_feature(enable = "neon")]
pub fn vqrshl_s8(a: int8x8_t, b: int8x8_t) -> int8x8_t;

/// Signed saturating rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshlq_s8)
#[target_feature(enable = "neon")]
pub fn vqrshlq_s8(a: int8x16_t, b: int8x16_t) -> int8x16_t;

/// Signed saturating rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshl_s16)
#[target_feature(enable = "neon")]
pub fn vqrshl_s16(a: int16x4_t, b: int16x4_t) -> int16x4_t;

/// Signed saturating rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshlq_s16)
#[target_feature(enable = "neon")]
pub fn vqrshlq_s16(a: int16x8_t, b: int16x8_t) -> int16x8_t;

/// Signed saturating rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshl_s32)
#[target_feature(enable = "neon")]
pub fn vqrshl_s32(a: int32x2_t, b: int32x2_t) -> int32x2_t;

/// Signed saturating rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshlq_s32)
#[target_feature(enable = "neon")]
pub fn vqrshlq_s32(a: int32x4_t, b: int32x4_t) -> int32x4_t;

/// Signed saturating rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshl_s64)
#[target_feature(enable = "neon")]
pub fn vqrshl_s64(a: int64x1_t, b: int64x1_t) -> int64x1_t;

/// Signed saturating rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshlq_s64)
#[target_feature(enable = "neon")]
pub fn vqrshlq_s64(a: int64x2_t, b: int64x2_t) -> int64x2_t;
```

## `vqrshl` and `vqrshlq` for `u8`, `u16`, `u32` and `u64`

```rust
/// Unsigned signed saturating rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshl_u8)
#[target_feature(enable = "neon")]
pub fn vqrshl_u8(a: uint8x8_t, b: int8x8_t) -> uint8x8_t;

/// Unsigned signed saturating rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshlq_u8)
#[target_feature(enable = "neon")]
pub fn vqrshlq_u8(a: uint8x16_t, b: int8x16_t) -> uint8x16_t;

/// Unsigned signed saturating rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshl_u16)
#[target_feature(enable = "neon")]
pub fn vqrshl_u16(a: uint16x4_t, b: int16x4_t) -> uint16x4_t;

/// Unsigned signed saturating rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshlq_u16)
#[target_feature(enable = "neon")]
pub fn vqrshlq_u16(a: uint16x8_t, b: int16x8_t) -> uint16x8_t;

/// Unsigned signed saturating rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshl_u32)
#[target_feature(enable = "neon")]
pub fn vqrshl_u32(a: uint32x2_t, b: int32x2_t) -> uint32x2_t;

/// Unsigned signed saturating rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshlq_u32)
#[target_feature(enable = "neon")]
pub fn vqrshlq_u32(a: uint32x4_t, b: int32x4_t) -> uint32x4_t;

/// Unsigned signed saturating rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshl_u64)
#[target_feature(enable = "neon")]
pub fn vqrshl_u64(a: uint64x1_t, b: int64x1_t) -> uint64x1_t;

/// Unsigned signed saturating rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshlq_u64)
#[target_feature(enable = "neon")]
pub fn vqrshlq_u64(a: uint64x2_t, b: int64x2_t) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L39136).
