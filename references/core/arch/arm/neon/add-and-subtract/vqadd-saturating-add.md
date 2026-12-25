# NEON `vqadd` and `vqaddq`: saturating add

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqadd` and `vqaddq` for `s8`, `s16`, `s32` and `s64`

```rust
/// Saturating add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqadd_s8)
#[target_feature(enable = "neon")]
pub fn vqadd_s8(a: int8x8_t, b: int8x8_t) -> int8x8_t;

/// Saturating add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqaddq_s8)
#[target_feature(enable = "neon")]
pub fn vqaddq_s8(a: int8x16_t, b: int8x16_t) -> int8x16_t;

/// Saturating add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqadd_s16)
#[target_feature(enable = "neon")]
pub fn vqadd_s16(a: int16x4_t, b: int16x4_t) -> int16x4_t;

/// Saturating add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqaddq_s16)
#[target_feature(enable = "neon")]
pub fn vqaddq_s16(a: int16x8_t, b: int16x8_t) -> int16x8_t;

/// Saturating add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqadd_s32)
#[target_feature(enable = "neon")]
pub fn vqadd_s32(a: int32x2_t, b: int32x2_t) -> int32x2_t;

/// Saturating add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqaddq_s32)
#[target_feature(enable = "neon")]
pub fn vqaddq_s32(a: int32x4_t, b: int32x4_t) -> int32x4_t;

/// Saturating add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqadd_s64)
#[target_feature(enable = "neon")]
pub fn vqadd_s64(a: int64x1_t, b: int64x1_t) -> int64x1_t;

/// Saturating add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqaddq_s64)
#[target_feature(enable = "neon")]
pub fn vqaddq_s64(a: int64x2_t, b: int64x2_t) -> int64x2_t;
```

## `vqadd` and `vqaddq` for `u8`, `u16`, `u32` and `u64`

```rust
/// Saturating add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqadd_u8)
#[target_feature(enable = "neon")]
pub fn vqadd_u8(a: uint8x8_t, b: uint8x8_t) -> uint8x8_t;

/// Saturating add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqaddq_u8)
#[target_feature(enable = "neon")]
pub fn vqaddq_u8(a: uint8x16_t, b: uint8x16_t) -> uint8x16_t;

/// Saturating add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqadd_u16)
#[target_feature(enable = "neon")]
pub fn vqadd_u16(a: uint16x4_t, b: uint16x4_t) -> uint16x4_t;

/// Saturating add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqaddq_u16)
#[target_feature(enable = "neon")]
pub fn vqaddq_u16(a: uint16x8_t, b: uint16x8_t) -> uint16x8_t;

/// Saturating add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqadd_u32)
#[target_feature(enable = "neon")]
pub fn vqadd_u32(a: uint32x2_t, b: uint32x2_t) -> uint32x2_t;

/// Saturating add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqaddq_u32)
#[target_feature(enable = "neon")]
pub fn vqaddq_u32(a: uint32x4_t, b: uint32x4_t) -> uint32x4_t;

/// Saturating add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqadd_u64)
#[target_feature(enable = "neon")]
pub fn vqadd_u64(a: uint64x1_t, b: uint64x1_t) -> uint64x1_t;

/// Saturating add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqaddq_u64)
#[target_feature(enable = "neon")]
pub fn vqaddq_u64(a: uint64x2_t, b: uint64x2_t) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L37253).
