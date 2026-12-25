# AArch64 NEON `vqmovn_high` and `vqmovun_high`: saturating narrowing into the upper half of a vector

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqmovn_high`

```rust
/// Signed saturating extract narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqmovn_high_s16)
#[target_feature(enable = "neon")]
pub fn vqmovn_high_s16(a: int8x8_t, b: int16x8_t) -> int8x16_t;

/// Signed saturating extract narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqmovn_high_s32)
#[target_feature(enable = "neon")]
pub fn vqmovn_high_s32(a: int16x4_t, b: int32x4_t) -> int16x8_t;

/// Signed saturating extract narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqmovn_high_s64)
#[target_feature(enable = "neon")]
pub fn vqmovn_high_s64(a: int32x2_t, b: int64x2_t) -> int32x4_t;

/// Signed saturating extract narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqmovn_high_u16)
#[target_feature(enable = "neon")]
pub fn vqmovn_high_u16(a: uint8x8_t, b: uint16x8_t) -> uint8x16_t;

/// Signed saturating extract narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqmovn_high_u32)
#[target_feature(enable = "neon")]
pub fn vqmovn_high_u32(a: uint16x4_t, b: uint32x4_t) -> uint16x8_t;

/// Signed saturating extract narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqmovn_high_u64)
#[target_feature(enable = "neon")]
pub fn vqmovn_high_u64(a: uint32x2_t, b: uint64x2_t) -> uint32x4_t;
```

## `vqmovun_high`

```rust
/// Signed saturating extract unsigned narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqmovun_high_s16)
#[target_feature(enable = "neon")]
pub fn vqmovun_high_s16(a: uint8x8_t, b: int16x8_t) -> uint8x16_t;

/// Signed saturating extract unsigned narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqmovun_high_s32)
#[target_feature(enable = "neon")]
pub fn vqmovun_high_s32(a: uint16x4_t, b: int32x4_t) -> uint16x8_t;

/// Signed saturating extract unsigned narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqmovun_high_s64)
#[target_feature(enable = "neon")]
pub fn vqmovun_high_s64(a: uint32x2_t, b: int64x2_t) -> uint32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L16900).
