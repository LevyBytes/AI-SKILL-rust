# NEON `vrshl` and `vrshlq`: rounding shift left by a vector

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vrshl` and `vrshlq` for `s8`, `s16`, `s32` and `s64`

```rust
/// Signed rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrshl_s8)
#[target_feature(enable = "neon")]
pub fn vrshl_s8(a: int8x8_t, b: int8x8_t) -> int8x8_t;

/// Signed rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrshlq_s8)
#[target_feature(enable = "neon")]
pub fn vrshlq_s8(a: int8x16_t, b: int8x16_t) -> int8x16_t;

/// Signed rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrshl_s16)
#[target_feature(enable = "neon")]
pub fn vrshl_s16(a: int16x4_t, b: int16x4_t) -> int16x4_t;

/// Signed rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrshlq_s16)
#[target_feature(enable = "neon")]
pub fn vrshlq_s16(a: int16x8_t, b: int16x8_t) -> int16x8_t;

/// Signed rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrshl_s32)
#[target_feature(enable = "neon")]
pub fn vrshl_s32(a: int32x2_t, b: int32x2_t) -> int32x2_t;

/// Signed rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrshlq_s32)
#[target_feature(enable = "neon")]
pub fn vrshlq_s32(a: int32x4_t, b: int32x4_t) -> int32x4_t;

/// Signed rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrshl_s64)
#[target_feature(enable = "neon")]
pub fn vrshl_s64(a: int64x1_t, b: int64x1_t) -> int64x1_t;

/// Signed rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrshlq_s64)
#[target_feature(enable = "neon")]
pub fn vrshlq_s64(a: int64x2_t, b: int64x2_t) -> int64x2_t;
```

## `vrshl` and `vrshlq` for `u8`, `u16`, `u32` and `u64`

```rust
/// Unsigned rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrshl_u8)
#[target_feature(enable = "neon")]
pub fn vrshl_u8(a: uint8x8_t, b: int8x8_t) -> uint8x8_t;

/// Unsigned rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrshlq_u8)
#[target_feature(enable = "neon")]
pub fn vrshlq_u8(a: uint8x16_t, b: int8x16_t) -> uint8x16_t;

/// Unsigned rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrshl_u16)
#[target_feature(enable = "neon")]
pub fn vrshl_u16(a: uint16x4_t, b: int16x4_t) -> uint16x4_t;

/// Unsigned rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrshlq_u16)
#[target_feature(enable = "neon")]
pub fn vrshlq_u16(a: uint16x8_t, b: int16x8_t) -> uint16x8_t;

/// Unsigned rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrshl_u32)
#[target_feature(enable = "neon")]
pub fn vrshl_u32(a: uint32x2_t, b: int32x2_t) -> uint32x2_t;

/// Unsigned rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrshlq_u32)
#[target_feature(enable = "neon")]
pub fn vrshlq_u32(a: uint32x4_t, b: int32x4_t) -> uint32x4_t;

/// Unsigned rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrshl_u64)
#[target_feature(enable = "neon")]
pub fn vrshl_u64(a: uint64x1_t, b: int64x1_t) -> uint64x1_t;

/// Unsigned rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrshlq_u64)
#[target_feature(enable = "neon")]
pub fn vrshlq_u64(a: uint64x2_t, b: int64x2_t) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L51524).
