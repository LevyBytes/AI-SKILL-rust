# NEON `vrsubhn`: rounding subtract that keeps the high half

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vrsubhn`

```rust
/// Rounding subtract returning high narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrsubhn_s16)
#[target_feature(enable = "neon")]
pub fn vrsubhn_s16(a: int16x8_t, b: int16x8_t) -> int8x8_t;

/// Rounding subtract returning high narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrsubhn_s32)
#[target_feature(enable = "neon")]
pub fn vrsubhn_s32(a: int32x4_t, b: int32x4_t) -> int16x4_t;

/// Rounding subtract returning high narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrsubhn_s64)
#[target_feature(enable = "neon")]
pub fn vrsubhn_s64(a: int64x2_t, b: int64x2_t) -> int32x2_t;

/// Rounding subtract returning high narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrsubhn_u16)
#[target_feature(enable = "neon")]
pub fn vrsubhn_u16(a: uint16x8_t, b: uint16x8_t) -> uint8x8_t;

/// Rounding subtract returning high narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrsubhn_u32)
#[target_feature(enable = "neon")]
pub fn vrsubhn_u32(a: uint32x4_t, b: uint32x4_t) -> uint16x4_t;

/// Rounding subtract returning high narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrsubhn_u64)
#[target_feature(enable = "neon")]
pub fn vrsubhn_u64(a: uint64x2_t, b: uint64x2_t) -> uint32x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L53192).
