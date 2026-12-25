# NEON `vqsub` and `vqsubq`: saturating subtract

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqsub` and `vqsubq` for `s8`, `s16`, `s32` and `s64`

```rust
/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqsub_s8)
#[target_feature(enable = "neon")]
pub fn vqsub_s8(a: int8x8_t, b: int8x8_t) -> int8x8_t;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqsubq_s8)
#[target_feature(enable = "neon")]
pub fn vqsubq_s8(a: int8x16_t, b: int8x16_t) -> int8x16_t;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqsub_s16)
#[target_feature(enable = "neon")]
pub fn vqsub_s16(a: int16x4_t, b: int16x4_t) -> int16x4_t;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqsubq_s16)
#[target_feature(enable = "neon")]
pub fn vqsubq_s16(a: int16x8_t, b: int16x8_t) -> int16x8_t;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqsub_s32)
#[target_feature(enable = "neon")]
pub fn vqsub_s32(a: int32x2_t, b: int32x2_t) -> int32x2_t;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqsubq_s32)
#[target_feature(enable = "neon")]
pub fn vqsubq_s32(a: int32x4_t, b: int32x4_t) -> int32x4_t;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqsub_s64)
#[target_feature(enable = "neon")]
pub fn vqsub_s64(a: int64x1_t, b: int64x1_t) -> int64x1_t;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqsubq_s64)
#[target_feature(enable = "neon")]
pub fn vqsubq_s64(a: int64x2_t, b: int64x2_t) -> int64x2_t;
```

## `vqsub` and `vqsubq` for `u8`, `u16`, `u32` and `u64`

```rust
/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqsub_u8)
#[target_feature(enable = "neon")]
pub fn vqsub_u8(a: uint8x8_t, b: uint8x8_t) -> uint8x8_t;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqsubq_u8)
#[target_feature(enable = "neon")]
pub fn vqsubq_u8(a: uint8x16_t, b: uint8x16_t) -> uint8x16_t;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqsub_u16)
#[target_feature(enable = "neon")]
pub fn vqsub_u16(a: uint16x4_t, b: uint16x4_t) -> uint16x4_t;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqsubq_u16)
#[target_feature(enable = "neon")]
pub fn vqsubq_u16(a: uint16x8_t, b: uint16x8_t) -> uint16x8_t;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqsub_u32)
#[target_feature(enable = "neon")]
pub fn vqsub_u32(a: uint32x2_t, b: uint32x2_t) -> uint32x2_t;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqsubq_u32)
#[target_feature(enable = "neon")]
pub fn vqsubq_u32(a: uint32x4_t, b: uint32x4_t) -> uint32x4_t;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqsub_u64)
#[target_feature(enable = "neon")]
pub fn vqsub_u64(a: uint64x1_t, b: uint64x1_t) -> uint64x1_t;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqsubq_u64)
#[target_feature(enable = "neon")]
pub fn vqsubq_u64(a: uint64x2_t, b: uint64x2_t) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L41342).
