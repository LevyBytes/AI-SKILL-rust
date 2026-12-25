# AArch64 NEON `vsli_n` for signed integers and `vslid_n`: shift left and insert

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vsli`

```rust
/// Shift Left and Insert (immediate)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsli_n_s8)
#[target_feature(enable = "neon")]
pub fn vsli_n_s8(a: int8x8_t, b: int8x8_t, const N: i32) -> int8x8_t;

/// Shift Left and Insert (immediate)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsliq_n_s8)
#[target_feature(enable = "neon")]
pub fn vsliq_n_s8(a: int8x16_t, b: int8x16_t, const N: i32) -> int8x16_t;

/// Shift Left and Insert (immediate)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsli_n_s16)
#[target_feature(enable = "neon")]
pub fn vsli_n_s16(a: int16x4_t, b: int16x4_t, const N: i32) -> int16x4_t;

/// Shift Left and Insert (immediate)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsliq_n_s16)
#[target_feature(enable = "neon")]
pub fn vsliq_n_s16(a: int16x8_t, b: int16x8_t, const N: i32) -> int16x8_t;

/// Shift Left and Insert (immediate)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsli_n_s32)
#[target_feature(enable = "neon")]
pub fn vsli_n_s32(a: int32x2_t, b: int32x2_t, const N: i32) -> int32x2_t;

/// Shift Left and Insert (immediate)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsliq_n_s32)
#[target_feature(enable = "neon")]
pub fn vsliq_n_s32(a: int32x4_t, b: int32x4_t, const N: i32) -> int32x4_t;

/// Shift Left and Insert (immediate)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsli_n_s64)
#[target_feature(enable = "neon")]
pub fn vsli_n_s64(a: int64x1_t, b: int64x1_t, const N: i32) -> int64x1_t;

/// Shift Left and Insert (immediate)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsliq_n_s64)
#[target_feature(enable = "neon")]
pub fn vsliq_n_s64(a: int64x2_t, b: int64x2_t, const N: i32) -> int64x2_t;
```

## `vslid`

```rust
/// Shift left and insert
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vslid_n_s64)
#[target_feature(enable = "neon")]
pub fn vslid_n_s64(a: i64, b: i64, const N: i32) -> i64;

/// Shift left and insert
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vslid_n_u64)
#[target_feature(enable = "neon")]
pub fn vslid_n_u64(a: u64, b: u64, const N: i32) -> u64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L23420).
