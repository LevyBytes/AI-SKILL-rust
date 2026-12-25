# NEON `vcls` and `vclsq`: counting leading sign bits

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcls`

```rust
/// Count leading sign bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcls_s8)
#[target_feature(enable = "neon")]
pub fn vcls_s8(a: int8x8_t) -> int8x8_t;

/// Count leading sign bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclsq_s8)
#[target_feature(enable = "neon")]
pub fn vclsq_s8(a: int8x16_t) -> int8x16_t;

/// Count leading sign bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcls_s16)
#[target_feature(enable = "neon")]
pub fn vcls_s16(a: int16x4_t) -> int16x4_t;

/// Count leading sign bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclsq_s16)
#[target_feature(enable = "neon")]
pub fn vclsq_s16(a: int16x8_t) -> int16x8_t;

/// Count leading sign bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcls_s32)
#[target_feature(enable = "neon")]
pub fn vcls_s32(a: int32x2_t) -> int32x2_t;

/// Count leading sign bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclsq_s32)
#[target_feature(enable = "neon")]
pub fn vclsq_s32(a: int32x4_t) -> int32x4_t;

/// Count leading sign bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcls_u8)
#[target_feature(enable = "neon")]
pub fn vcls_u8(a: uint8x8_t) -> int8x8_t;

/// Count leading sign bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclsq_u8)
#[target_feature(enable = "neon")]
pub fn vclsq_u8(a: uint8x16_t) -> int8x16_t;
```

```rust
/// Count leading sign bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcls_u16)
#[target_feature(enable = "neon")]
pub fn vcls_u16(a: uint16x4_t) -> int16x4_t;

/// Count leading sign bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclsq_u16)
#[target_feature(enable = "neon")]
pub fn vclsq_u16(a: uint16x8_t) -> int16x8_t;

/// Count leading sign bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcls_u32)
#[target_feature(enable = "neon")]
pub fn vcls_u32(a: uint32x2_t) -> int32x2_t;

/// Count leading sign bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclsq_u32)
#[target_feature(enable = "neon")]
pub fn vclsq_u32(a: uint32x4_t) -> int32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L6716).
