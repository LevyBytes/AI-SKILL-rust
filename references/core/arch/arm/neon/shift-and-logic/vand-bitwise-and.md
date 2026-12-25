# NEON `vand` and `vandq`: bitwise AND

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vand` and `vandq` for `s8`, `s16`, `s32` and `s64`

```rust
/// Vector bitwise and
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vand_s8)
#[target_feature(enable = "neon")]
pub fn vand_s8(a: int8x8_t, b: int8x8_t) -> int8x8_t;

/// Vector bitwise and
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vandq_s8)
#[target_feature(enable = "neon")]
pub fn vandq_s8(a: int8x16_t, b: int8x16_t) -> int8x16_t;

/// Vector bitwise and
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vand_s16)
#[target_feature(enable = "neon")]
pub fn vand_s16(a: int16x4_t, b: int16x4_t) -> int16x4_t;

/// Vector bitwise and
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vandq_s16)
#[target_feature(enable = "neon")]
pub fn vandq_s16(a: int16x8_t, b: int16x8_t) -> int16x8_t;

/// Vector bitwise and
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vand_s32)
#[target_feature(enable = "neon")]
pub fn vand_s32(a: int32x2_t, b: int32x2_t) -> int32x2_t;

/// Vector bitwise and
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vandq_s32)
#[target_feature(enable = "neon")]
pub fn vandq_s32(a: int32x4_t, b: int32x4_t) -> int32x4_t;

/// Vector bitwise and
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vand_s64)
#[target_feature(enable = "neon")]
pub fn vand_s64(a: int64x1_t, b: int64x1_t) -> int64x1_t;

/// Vector bitwise and
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vandq_s64)
#[target_feature(enable = "neon")]
pub fn vandq_s64(a: int64x2_t, b: int64x2_t) -> int64x2_t;
```

## `vand` and `vandq` for `u8`, `u16`, `u32` and `u64`

```rust
/// Vector bitwise and
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vand_u8)
#[target_feature(enable = "neon")]
pub fn vand_u8(a: uint8x8_t, b: uint8x8_t) -> uint8x8_t;

/// Vector bitwise and
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vandq_u8)
#[target_feature(enable = "neon")]
pub fn vandq_u8(a: uint8x16_t, b: uint8x16_t) -> uint8x16_t;

/// Vector bitwise and
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vand_u16)
#[target_feature(enable = "neon")]
pub fn vand_u16(a: uint16x4_t, b: uint16x4_t) -> uint16x4_t;

/// Vector bitwise and
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vandq_u16)
#[target_feature(enable = "neon")]
pub fn vandq_u16(a: uint16x8_t, b: uint16x8_t) -> uint16x8_t;

/// Vector bitwise and
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vand_u32)
#[target_feature(enable = "neon")]
pub fn vand_u32(a: uint32x2_t, b: uint32x2_t) -> uint32x2_t;

/// Vector bitwise and
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vandq_u32)
#[target_feature(enable = "neon")]
pub fn vandq_u32(a: uint32x4_t, b: uint32x4_t) -> uint32x4_t;

/// Vector bitwise and
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vand_u64)
#[target_feature(enable = "neon")]
pub fn vand_u64(a: uint64x1_t, b: uint64x1_t) -> uint64x1_t;

/// Vector bitwise and
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vandq_u64)
#[target_feature(enable = "neon")]
pub fn vandq_u64(a: uint64x2_t, b: uint64x2_t) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L3438).
