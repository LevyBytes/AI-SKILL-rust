# NEON `vaddhn` and `vaddhn_high`: add and keep the high half of each lane

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vaddhn`

```rust
/// Add returning High Narrow.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddhn_s16)
#[target_feature(enable = "neon")]
pub fn vaddhn_s16(a: int16x8_t, b: int16x8_t) -> int8x8_t;

/// Add returning High Narrow.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddhn_s32)
#[target_feature(enable = "neon")]
pub fn vaddhn_s32(a: int32x4_t, b: int32x4_t) -> int16x4_t;

/// Add returning High Narrow.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddhn_s64)
#[target_feature(enable = "neon")]
pub fn vaddhn_s64(a: int64x2_t, b: int64x2_t) -> int32x2_t;

/// Add returning High Narrow.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddhn_u16)
#[target_feature(enable = "neon")]
pub fn vaddhn_u16(a: uint16x8_t, b: uint16x8_t) -> uint8x8_t;

/// Add returning High Narrow.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddhn_u32)
#[target_feature(enable = "neon")]
pub fn vaddhn_u32(a: uint32x4_t, b: uint32x4_t) -> uint16x4_t;

/// Add returning High Narrow.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddhn_u64)
#[target_feature(enable = "neon")]
pub fn vaddhn_u64(a: uint64x2_t, b: uint64x2_t) -> uint32x2_t;
```

## `vaddhn_high`

```rust
/// Add returning High Narrow (high half).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddhn_high_s16)
#[target_feature(enable = "neon")]
pub fn vaddhn_high_s16(r: int8x8_t, a: int16x8_t, b: int16x8_t) -> int8x16_t;

/// Add returning High Narrow (high half).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddhn_high_s32)
#[target_feature(enable = "neon")]
pub fn vaddhn_high_s32(r: int16x4_t, a: int32x4_t, b: int32x4_t) -> int16x8_t;

/// Add returning High Narrow (high half).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddhn_high_s64)
#[target_feature(enable = "neon")]
pub fn vaddhn_high_s64(r: int32x2_t, a: int64x2_t, b: int64x2_t) -> int32x4_t;

/// Add returning High Narrow (high half).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddhn_high_u16)
#[target_feature(enable = "neon")]
pub fn vaddhn_high_u16(r: uint8x8_t, a: uint16x8_t, b: uint16x8_t) -> uint8x16_t;

/// Add returning High Narrow (high half).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddhn_high_u32)
#[target_feature(enable = "neon")]
pub fn vaddhn_high_u32(r: uint16x4_t, a: uint32x4_t, b: uint32x4_t) -> uint16x8_t;

/// Add returning High Narrow (high half).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddhn_high_u64)
#[target_feature(enable = "neon")]
pub fn vaddhn_high_u64(r: uint32x2_t, a: uint64x2_t, b: uint64x2_t) -> uint32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L2371).
