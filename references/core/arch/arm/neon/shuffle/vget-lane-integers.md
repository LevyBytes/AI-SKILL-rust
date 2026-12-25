# NEON `vget_lane` and `vgetq_lane` for integers: reading one lane

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vget_lane` and `vgetq_lane` for `s8`, `s16`, `s32` and `s64`

```rust
/// Move vector element to general-purpose register
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vget_lane_s16)
#[target_feature(enable = "neon")]
pub fn vget_lane_s16(v: int16x4_t, const IMM5: i32) -> i16;

/// Move vector element to general-purpose register
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vget_lane_s32)
#[target_feature(enable = "neon")]
pub fn vget_lane_s32(v: int32x2_t, const IMM5: i32) -> i32;

/// Move vector element to general-purpose register
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vget_lane_s8)
#[target_feature(enable = "neon")]
pub fn vget_lane_s8(v: int8x8_t, const IMM5: i32) -> i8;

/// Move vector element to general-purpose register
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vgetq_lane_s16)
#[target_feature(enable = "neon")]
pub fn vgetq_lane_s16(v: int16x8_t, const IMM5: i32) -> i16;

/// Move vector element to general-purpose register
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vgetq_lane_s32)
#[target_feature(enable = "neon")]
pub fn vgetq_lane_s32(v: int32x4_t, const IMM5: i32) -> i32;

/// Move vector element to general-purpose register
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vgetq_lane_s64)
#[target_feature(enable = "neon")]
pub fn vgetq_lane_s64(v: int64x2_t, const IMM5: i32) -> i64;

/// Move vector element to general-purpose register
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vgetq_lane_s8)
#[target_feature(enable = "neon")]
pub fn vgetq_lane_s8(v: int8x16_t, const IMM5: i32) -> i8;

/// Move vector element to general-purpose register
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vget_lane_s64)
#[target_feature(enable = "neon")]
pub fn vget_lane_s64(v: int64x1_t, const IMM5: i32) -> i64;
```

## `vget_lane` and `vgetq_lane` for `u8`, `u16`, `u32` and `u64`

```rust
/// Move vector element to general-purpose register
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vget_lane_u16)
#[target_feature(enable = "neon")]
pub fn vget_lane_u16(v: uint16x4_t, const IMM5: i32) -> u16;

/// Move vector element to general-purpose register
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vget_lane_u32)
#[target_feature(enable = "neon")]
pub fn vget_lane_u32(v: uint32x2_t, const IMM5: i32) -> u32;

/// Move vector element to general-purpose register
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vget_lane_u8)
#[target_feature(enable = "neon")]
pub fn vget_lane_u8(v: uint8x8_t, const IMM5: i32) -> u8;

/// Move vector element to general-purpose register
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vgetq_lane_u16)
#[target_feature(enable = "neon")]
pub fn vgetq_lane_u16(v: uint16x8_t, const IMM5: i32) -> u16;

/// Move vector element to general-purpose register
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vgetq_lane_u32)
#[target_feature(enable = "neon")]
pub fn vgetq_lane_u32(v: uint32x4_t, const IMM5: i32) -> u32;

/// Move vector element to general-purpose register
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vgetq_lane_u64)
#[target_feature(enable = "neon")]
pub fn vgetq_lane_u64(v: uint64x2_t, const IMM5: i32) -> u64;

/// Move vector element to general-purpose register
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vgetq_lane_u8)
#[target_feature(enable = "neon")]
pub fn vgetq_lane_u8(v: uint8x16_t, const IMM5: i32) -> u8;

/// Move vector element to general-purpose register
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vget_lane_u64)
#[target_feature(enable = "neon")]
pub fn vget_lane_u64(v: uint64x1_t, const IMM5: i32) -> u64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L16229).
