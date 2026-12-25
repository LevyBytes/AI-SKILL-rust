# NEON `vaddw` and `vaddw_high`: adding a narrow vector to a wide one

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vaddw`

```rust
/// Add Wide
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddw_s16)
#[target_feature(enable = "neon")]
pub fn vaddw_s16(a: int32x4_t, b: int16x4_t) -> int32x4_t;

/// Add Wide
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddw_s32)
#[target_feature(enable = "neon")]
pub fn vaddw_s32(a: int64x2_t, b: int32x2_t) -> int64x2_t;

/// Add Wide
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddw_s8)
#[target_feature(enable = "neon")]
pub fn vaddw_s8(a: int16x8_t, b: int8x8_t) -> int16x8_t;

/// Add Wide
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddw_u16)
#[target_feature(enable = "neon")]
pub fn vaddw_u16(a: uint32x4_t, b: uint16x4_t) -> uint32x4_t;

/// Add Wide
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddw_u32)
#[target_feature(enable = "neon")]
pub fn vaddw_u32(a: uint64x2_t, b: uint32x2_t) -> uint64x2_t;

/// Add Wide
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddw_u8)
#[target_feature(enable = "neon")]
pub fn vaddw_u8(a: uint16x8_t, b: uint8x8_t) -> uint16x8_t;
```

## `vaddw_high`

```rust
/// Add Wide (high half).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddw_high_s16)
#[target_feature(enable = "neon")]
pub fn vaddw_high_s16(a: int32x4_t, b: int16x8_t) -> int32x4_t;

/// Add Wide (high half).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddw_high_s32)
#[target_feature(enable = "neon")]
pub fn vaddw_high_s32(a: int64x2_t, b: int32x4_t) -> int64x2_t;

/// Add Wide (high half).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddw_high_s8)
#[target_feature(enable = "neon")]
pub fn vaddw_high_s8(a: int16x8_t, b: int8x16_t) -> int16x8_t;

/// Add Wide (high half).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddw_high_u16)
#[target_feature(enable = "neon")]
pub fn vaddw_high_u16(a: uint32x4_t, b: uint16x8_t) -> uint32x4_t;

/// Add Wide (high half).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddw_high_u32)
#[target_feature(enable = "neon")]
pub fn vaddw_high_u32(a: uint64x2_t, b: uint32x4_t) -> uint64x2_t;

/// Add Wide (high half).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddw_high_u8)
#[target_feature(enable = "neon")]
pub fn vaddw_high_u8(a: uint16x8_t, b: uint8x16_t) -> uint16x8_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L3028).
