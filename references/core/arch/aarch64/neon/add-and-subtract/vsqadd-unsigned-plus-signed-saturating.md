# AArch64 NEON `vsqadd` and `vsqaddq`: saturating sum of an unsigned and a signed vector

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vsqadd`

```rust
/// Unsigned saturating Accumulate of Signed value.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsqadd_u8)
#[target_feature(enable = "neon")]
pub fn vsqadd_u8(a: uint8x8_t, b: int8x8_t) -> uint8x8_t;

/// Unsigned saturating Accumulate of Signed value.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsqaddq_u8)
#[target_feature(enable = "neon")]
pub fn vsqaddq_u8(a: uint8x16_t, b: int8x16_t) -> uint8x16_t;

/// Unsigned saturating Accumulate of Signed value.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsqadd_u16)
#[target_feature(enable = "neon")]
pub fn vsqadd_u16(a: uint16x4_t, b: int16x4_t) -> uint16x4_t;

/// Unsigned saturating Accumulate of Signed value.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsqaddq_u16)
#[target_feature(enable = "neon")]
pub fn vsqaddq_u16(a: uint16x8_t, b: int16x8_t) -> uint16x8_t;

/// Unsigned saturating Accumulate of Signed value.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsqadd_u32)
#[target_feature(enable = "neon")]
pub fn vsqadd_u32(a: uint32x2_t, b: int32x2_t) -> uint32x2_t;

/// Unsigned saturating Accumulate of Signed value.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsqaddq_u32)
#[target_feature(enable = "neon")]
pub fn vsqaddq_u32(a: uint32x4_t, b: int32x4_t) -> uint32x4_t;

/// Unsigned saturating Accumulate of Signed value.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsqadd_u64)
#[target_feature(enable = "neon")]
pub fn vsqadd_u64(a: uint64x1_t, b: int64x1_t) -> uint64x1_t;

/// Unsigned saturating Accumulate of Signed value.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsqaddq_u64)
#[target_feature(enable = "neon")]
pub fn vsqaddq_u64(a: uint64x2_t, b: int64x2_t) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L24113).
