# AArch64 NEON `vsri_n` for signed integers and `vsrid_n`: shift right and insert

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vsri`

```rust
/// Shift Right and Insert (immediate)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsri_n_s8)
#[target_feature(enable = "neon")]
pub fn vsri_n_s8(a: int8x8_t, b: int8x8_t, const N: i32) -> int8x8_t;

/// Shift Right and Insert (immediate)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsriq_n_s8)
#[target_feature(enable = "neon")]
pub fn vsriq_n_s8(a: int8x16_t, b: int8x16_t, const N: i32) -> int8x16_t;

/// Shift Right and Insert (immediate)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsri_n_s16)
#[target_feature(enable = "neon")]
pub fn vsri_n_s16(a: int16x4_t, b: int16x4_t, const N: i32) -> int16x4_t;

/// Shift Right and Insert (immediate)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsriq_n_s16)
#[target_feature(enable = "neon")]
pub fn vsriq_n_s16(a: int16x8_t, b: int16x8_t, const N: i32) -> int16x8_t;

/// Shift Right and Insert (immediate)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsri_n_s32)
#[target_feature(enable = "neon")]
pub fn vsri_n_s32(a: int32x2_t, b: int32x2_t, const N: i32) -> int32x2_t;

/// Shift Right and Insert (immediate)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsriq_n_s32)
#[target_feature(enable = "neon")]
pub fn vsriq_n_s32(a: int32x4_t, b: int32x4_t, const N: i32) -> int32x4_t;

/// Shift Right and Insert (immediate)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsri_n_s64)
#[target_feature(enable = "neon")]
pub fn vsri_n_s64(a: int64x1_t, b: int64x1_t, const N: i32) -> int64x1_t;

/// Shift Right and Insert (immediate)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsriq_n_s64)
#[target_feature(enable = "neon")]
pub fn vsriq_n_s64(a: int64x2_t, b: int64x2_t, const N: i32) -> int64x2_t;
```

## `vsrid`

```rust
/// Shift right and insert
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsrid_n_s64)
#[target_feature(enable = "neon")]
pub fn vsrid_n_s64(a: i64, b: i64, const N: i32) -> i64;

/// Shift right and insert
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsrid_n_u64)
#[target_feature(enable = "neon")]
pub fn vsrid_n_u64(a: u64, b: u64, const N: i32) -> u64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L24358).
