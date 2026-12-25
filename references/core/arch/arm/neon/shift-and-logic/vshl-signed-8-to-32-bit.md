# NEON `vshl` and `vshl_n` for signed 8- to 32-bit lanes: shift left

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vshl`

```rust
/// Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshl_n_s8)
#[target_feature(enable = "neon")]
pub fn vshl_n_s8(a: int8x8_t, const N: i32) -> int8x8_t;

/// Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshlq_n_s8)
#[target_feature(enable = "neon")]
pub fn vshlq_n_s8(a: int8x16_t, const N: i32) -> int8x16_t;

/// Signed Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshl_s8)
#[target_feature(enable = "neon")]
pub fn vshl_s8(a: int8x8_t, b: int8x8_t) -> int8x8_t;

/// Signed Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshlq_s8)
#[target_feature(enable = "neon")]
pub fn vshlq_s8(a: int8x16_t, b: int8x16_t) -> int8x16_t;

/// Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshl_n_s16)
#[target_feature(enable = "neon")]
pub fn vshl_n_s16(a: int16x4_t, const N: i32) -> int16x4_t;

/// Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshlq_n_s16)
#[target_feature(enable = "neon")]
pub fn vshlq_n_s16(a: int16x8_t, const N: i32) -> int16x8_t;

/// Signed Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshl_s16)
#[target_feature(enable = "neon")]
pub fn vshl_s16(a: int16x4_t, b: int16x4_t) -> int16x4_t;

/// Signed Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshlq_s16)
#[target_feature(enable = "neon")]
pub fn vshlq_s16(a: int16x8_t, b: int16x8_t) -> int16x8_t;
```

```rust
/// Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshl_n_s32)
#[target_feature(enable = "neon")]
pub fn vshl_n_s32(a: int32x2_t, const N: i32) -> int32x2_t;

/// Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshlq_n_s32)
#[target_feature(enable = "neon")]
pub fn vshlq_n_s32(a: int32x4_t, const N: i32) -> int32x4_t;

/// Signed Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshl_s32)
#[target_feature(enable = "neon")]
pub fn vshl_s32(a: int32x2_t, b: int32x2_t) -> int32x2_t;

/// Signed Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshlq_s32)
#[target_feature(enable = "neon")]
pub fn vshlq_s32(a: int32x4_t, b: int32x4_t) -> int32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L55383).
