# NEON `vdup_n` and `vdupq_n` for integers: broadcast of a scalar

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vdup_n` and `vdupq_n` for `s8`, `s16`, `s32` and `s64`

```rust
/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_n_s16)
#[target_feature(enable = "neon")]
pub fn vdup_n_s16(value: i16) -> int16x4_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_n_s32)
#[target_feature(enable = "neon")]
pub fn vdup_n_s32(value: i32) -> int32x2_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_n_s64)
#[target_feature(enable = "neon")]
pub fn vdup_n_s64(value: i64) -> int64x1_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_n_s8)
#[target_feature(enable = "neon")]
pub fn vdup_n_s8(value: i8) -> int8x8_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_n_s16)
#[target_feature(enable = "neon")]
pub fn vdupq_n_s16(value: i16) -> int16x8_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_n_s32)
#[target_feature(enable = "neon")]
pub fn vdupq_n_s32(value: i32) -> int32x4_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_n_s64)
#[target_feature(enable = "neon")]
pub fn vdupq_n_s64(value: i64) -> int64x2_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_n_s8)
#[target_feature(enable = "neon")]
pub fn vdupq_n_s8(value: i8) -> int8x16_t;
```

## `vdup_n` and `vdupq_n` for `u8`, `u16`, `u32` and `u64`

```rust
/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_n_u16)
#[target_feature(enable = "neon")]
pub fn vdup_n_u16(value: u16) -> uint16x4_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_n_u32)
#[target_feature(enable = "neon")]
pub fn vdup_n_u32(value: u32) -> uint32x2_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_n_u64)
#[target_feature(enable = "neon")]
pub fn vdup_n_u64(value: u64) -> uint64x1_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_n_u8)
#[target_feature(enable = "neon")]
pub fn vdup_n_u8(value: u8) -> uint8x8_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_n_u16)
#[target_feature(enable = "neon")]
pub fn vdupq_n_u16(value: u16) -> uint16x8_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_n_u32)
#[target_feature(enable = "neon")]
pub fn vdupq_n_u32(value: u32) -> uint32x4_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_n_u64)
#[target_feature(enable = "neon")]
pub fn vdupq_n_u64(value: u64) -> uint64x2_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_n_u8)
#[target_feature(enable = "neon")]
pub fn vdupq_n_u8(value: u8) -> uint8x16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L12386).
