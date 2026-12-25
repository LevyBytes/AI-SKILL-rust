# AArch64 NEON `vqrshrn_high_n` and `vqrshrun_high_n`: rounding right shift with saturating narrowing into the upper half

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqrshrn_high`

```rust
/// Signed saturating rounded shift right narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshrn_high_n_s16)
#[target_feature(enable = "neon")]
pub fn vqrshrn_high_n_s16(a: int8x8_t, b: int16x8_t, const N: i32) -> int8x16_t;

/// Signed saturating rounded shift right narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshrn_high_n_s32)
#[target_feature(enable = "neon")]
pub fn vqrshrn_high_n_s32(a: int16x4_t, b: int32x4_t, const N: i32) -> int16x8_t;

/// Signed saturating rounded shift right narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshrn_high_n_s64)
#[target_feature(enable = "neon")]
pub fn vqrshrn_high_n_s64(a: int32x2_t, b: int64x2_t, const N: i32) -> int32x4_t;

/// Unsigned saturating rounded shift right narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshrn_high_n_u16)
#[target_feature(enable = "neon")]
pub fn vqrshrn_high_n_u16(a: uint8x8_t, b: uint16x8_t, const N: i32) -> uint8x16_t;

/// Unsigned saturating rounded shift right narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshrn_high_n_u32)
#[target_feature(enable = "neon")]
pub fn vqrshrn_high_n_u32(a: uint16x4_t, b: uint32x4_t, const N: i32) -> uint16x8_t;

/// Unsigned saturating rounded shift right narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshrn_high_n_u64)
#[target_feature(enable = "neon")]
pub fn vqrshrn_high_n_u64(a: uint32x2_t, b: uint64x2_t, const N: i32) -> uint32x4_t;
```

## `vqrshrun_high`

```rust
/// Signed saturating rounded shift right unsigned narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshrun_high_n_s16)
#[target_feature(enable = "neon")]
pub fn vqrshrun_high_n_s16(a: uint8x8_t, b: int16x8_t, const N: i32) -> uint8x16_t;

/// Signed saturating rounded shift right unsigned narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshrun_high_n_s32)
#[target_feature(enable = "neon")]
pub fn vqrshrun_high_n_s32(a: uint16x4_t, b: int32x4_t, const N: i32) -> uint16x8_t;

/// Signed saturating rounded shift right unsigned narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshrun_high_n_s64)
#[target_feature(enable = "neon")]
pub fn vqrshrun_high_n_s64(a: uint32x2_t, b: int64x2_t, const N: i32) -> uint32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L17771).
