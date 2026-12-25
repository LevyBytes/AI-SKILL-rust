# AArch64 NEON `vaddlv` and `vaddlvq`: sum of all lanes in a wider type

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vaddlv`

```rust
/// Signed Add Long across Vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddlv_s16)
#[target_feature(enable = "neon")]
pub fn vaddlv_s16(a: int16x4_t) -> i32;

/// Signed Add Long across Vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddlvq_s16)
#[target_feature(enable = "neon")]
pub fn vaddlvq_s16(a: int16x8_t) -> i32;

/// Signed Add Long across Vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddlvq_s32)
#[target_feature(enable = "neon")]
pub fn vaddlvq_s32(a: int32x4_t) -> i64;

/// Signed Add Long across Vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddlv_s32)
#[target_feature(enable = "neon")]
pub fn vaddlv_s32(a: int32x2_t) -> i64;

/// Signed Add Long across Vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddlv_s8)
#[target_feature(enable = "neon")]
pub fn vaddlv_s8(a: int8x8_t) -> i16;

/// Signed Add Long across Vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddlvq_s8)
#[target_feature(enable = "neon")]
pub fn vaddlvq_s8(a: int8x16_t) -> i16;

/// Unsigned Add Long across Vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddlv_u16)
#[target_feature(enable = "neon")]
pub fn vaddlv_u16(a: uint16x4_t) -> u32;

/// Unsigned Add Long across Vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddlvq_u16)
#[target_feature(enable = "neon")]
pub fn vaddlvq_u16(a: uint16x8_t) -> u32;
```

```rust
/// Unsigned Add Long across Vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddlvq_u32)
#[target_feature(enable = "neon")]
pub fn vaddlvq_u32(a: uint32x4_t) -> u64;

/// Unsigned Add Long across Vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddlv_u32)
#[target_feature(enable = "neon")]
pub fn vaddlv_u32(a: uint32x2_t) -> u64;

/// Unsigned Add Long across Vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddlv_u8)
#[target_feature(enable = "neon")]
pub fn vaddlv_u8(a: uint8x8_t) -> u16;

/// Unsigned Add Long across Vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddlvq_u8)
#[target_feature(enable = "neon")]
pub fn vaddlvq_u8(a: uint8x16_t) -> u16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L381).
