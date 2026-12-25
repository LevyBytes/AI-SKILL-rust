# NEON `vraddhn` and `vraddhn_high`: rounding add that keeps the high half

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vraddhn`

```rust
/// Rounding Add returning High Narrow.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vraddhn_s16)
#[target_feature(enable = "neon")]
pub fn vraddhn_s16(a: int16x8_t, b: int16x8_t) -> int8x8_t;

/// Rounding Add returning High Narrow.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vraddhn_s32)
#[target_feature(enable = "neon")]
pub fn vraddhn_s32(a: int32x4_t, b: int32x4_t) -> int16x4_t;

/// Rounding Add returning High Narrow.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vraddhn_s64)
#[target_feature(enable = "neon")]
pub fn vraddhn_s64(a: int64x2_t, b: int64x2_t) -> int32x2_t;

/// Rounding Add returning High Narrow.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vraddhn_u16)
#[target_feature(enable = "neon")]
pub fn vraddhn_u16(a: uint16x8_t, b: uint16x8_t) -> uint8x8_t;

/// Rounding Add returning High Narrow.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vraddhn_u32)
#[target_feature(enable = "neon")]
pub fn vraddhn_u32(a: uint32x4_t, b: uint32x4_t) -> uint16x4_t;

/// Rounding Add returning High Narrow.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vraddhn_u64)
#[target_feature(enable = "neon")]
pub fn vraddhn_u64(a: uint64x2_t, b: uint64x2_t) -> uint32x2_t;
```

## `vraddhn_high`

```rust
/// Rounding Add returning High Narrow (high half).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vraddhn_high_s16)
#[target_feature(enable = "neon")]
pub fn vraddhn_high_s16(a: int8x8_t, b: int16x8_t, c: int16x8_t) -> int8x16_t;

/// Rounding Add returning High Narrow (high half).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vraddhn_high_s32)
#[target_feature(enable = "neon")]
pub fn vraddhn_high_s32(a: int16x4_t, b: int32x4_t, c: int32x4_t) -> int16x8_t;

/// Rounding Add returning High Narrow (high half).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vraddhn_high_s64)
#[target_feature(enable = "neon")]
pub fn vraddhn_high_s64(a: int32x2_t, b: int64x2_t, c: int64x2_t) -> int32x4_t;

/// Rounding Add returning High Narrow (high half).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vraddhn_high_u16)
#[target_feature(enable = "neon")]
pub fn vraddhn_high_u16(a: uint8x8_t, b: uint16x8_t, c: uint16x8_t) -> uint8x16_t;

/// Rounding Add returning High Narrow (high half).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vraddhn_high_u32)
#[target_feature(enable = "neon")]
pub fn vraddhn_high_u32(a: uint16x4_t, b: uint32x4_t, c: uint32x4_t) -> uint16x8_t;

/// Rounding Add returning High Narrow (high half).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vraddhn_high_u64)
#[target_feature(enable = "neon")]
pub fn vraddhn_high_u64(a: uint32x2_t, b: uint64x2_t, c: uint64x2_t) -> uint32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L41840).
