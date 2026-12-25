# NEON `vsra_n` and `vsraq_n`: shift right by a constant and accumulate

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vsra_n` and `vsraq_n` for `s8`, `s16`, `s32` and `s64`

```rust
/// Signed shift right and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsra_n_s8)
#[target_feature(enable = "neon")]
pub fn vsra_n_s8(a: int8x8_t, b: int8x8_t, const N: i32) -> int8x8_t;

/// Signed shift right and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsraq_n_s8)
#[target_feature(enable = "neon")]
pub fn vsraq_n_s8(a: int8x16_t, b: int8x16_t, const N: i32) -> int8x16_t;

/// Signed shift right and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsra_n_s16)
#[target_feature(enable = "neon")]
pub fn vsra_n_s16(a: int16x4_t, b: int16x4_t, const N: i32) -> int16x4_t;

/// Signed shift right and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsraq_n_s16)
#[target_feature(enable = "neon")]
pub fn vsraq_n_s16(a: int16x8_t, b: int16x8_t, const N: i32) -> int16x8_t;

/// Signed shift right and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsra_n_s32)
#[target_feature(enable = "neon")]
pub fn vsra_n_s32(a: int32x2_t, b: int32x2_t, const N: i32) -> int32x2_t;

/// Signed shift right and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsraq_n_s32)
#[target_feature(enable = "neon")]
pub fn vsraq_n_s32(a: int32x4_t, b: int32x4_t, const N: i32) -> int32x4_t;

/// Signed shift right and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsra_n_s64)
#[target_feature(enable = "neon")]
pub fn vsra_n_s64(a: int64x1_t, b: int64x1_t, const N: i32) -> int64x1_t;

/// Signed shift right and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsraq_n_s64)
#[target_feature(enable = "neon")]
pub fn vsraq_n_s64(a: int64x2_t, b: int64x2_t, const N: i32) -> int64x2_t;
```

## `vsra_n` and `vsraq_n` for `u8`, `u16`, `u32` and `u64`

```rust
/// Unsigned shift right and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsra_n_u8)
#[target_feature(enable = "neon")]
pub fn vsra_n_u8(a: uint8x8_t, b: uint8x8_t, const N: i32) -> uint8x8_t;

/// Unsigned shift right and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsraq_n_u8)
#[target_feature(enable = "neon")]
pub fn vsraq_n_u8(a: uint8x16_t, b: uint8x16_t, const N: i32) -> uint8x16_t;

/// Unsigned shift right and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsra_n_u16)
#[target_feature(enable = "neon")]
pub fn vsra_n_u16(a: uint16x4_t, b: uint16x4_t, const N: i32) -> uint16x4_t;

/// Unsigned shift right and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsraq_n_u16)
#[target_feature(enable = "neon")]
pub fn vsraq_n_u16(a: uint16x8_t, b: uint16x8_t, const N: i32) -> uint16x8_t;

/// Unsigned shift right and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsra_n_u32)
#[target_feature(enable = "neon")]
pub fn vsra_n_u32(a: uint32x2_t, b: uint32x2_t, const N: i32) -> uint32x2_t;

/// Unsigned shift right and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsraq_n_u32)
#[target_feature(enable = "neon")]
pub fn vsraq_n_u32(a: uint32x4_t, b: uint32x4_t, const N: i32) -> uint32x4_t;

/// Unsigned shift right and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsra_n_u64)
#[target_feature(enable = "neon")]
pub fn vsra_n_u64(a: uint64x1_t, b: uint64x1_t, const N: i32) -> uint64x1_t;

/// Unsigned shift right and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsraq_n_u64)
#[target_feature(enable = "neon")]
pub fn vsraq_n_u64(a: uint64x2_t, b: uint64x2_t, const N: i32) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L57147).
