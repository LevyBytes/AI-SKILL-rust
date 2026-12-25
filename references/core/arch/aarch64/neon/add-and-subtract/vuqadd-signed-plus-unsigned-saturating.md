# AArch64 NEON `vuqadd` and `vuqaddq`: saturating sum of a signed and an unsigned vector

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vuqadd`

```rust
/// Signed saturating Accumulate of Unsigned value.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vuqadd_s8)
#[target_feature(enable = "neon")]
pub fn vuqadd_s8(a: int8x8_t, b: uint8x8_t) -> int8x8_t;

/// Signed saturating Accumulate of Unsigned value.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vuqaddq_s8)
#[target_feature(enable = "neon")]
pub fn vuqaddq_s8(a: int8x16_t, b: uint8x16_t) -> int8x16_t;

/// Signed saturating Accumulate of Unsigned value.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vuqadd_s16)
#[target_feature(enable = "neon")]
pub fn vuqadd_s16(a: int16x4_t, b: uint16x4_t) -> int16x4_t;

/// Signed saturating Accumulate of Unsigned value.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vuqaddq_s16)
#[target_feature(enable = "neon")]
pub fn vuqaddq_s16(a: int16x8_t, b: uint16x8_t) -> int16x8_t;

/// Signed saturating Accumulate of Unsigned value.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vuqadd_s32)
#[target_feature(enable = "neon")]
pub fn vuqadd_s32(a: int32x2_t, b: uint32x2_t) -> int32x2_t;

/// Signed saturating Accumulate of Unsigned value.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vuqaddq_s32)
#[target_feature(enable = "neon")]
pub fn vuqaddq_s32(a: int32x4_t, b: uint32x4_t) -> int32x4_t;

/// Signed saturating Accumulate of Unsigned value.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vuqadd_s64)
#[target_feature(enable = "neon")]
pub fn vuqadd_s64(a: int64x1_t, b: uint64x1_t) -> int64x1_t;

/// Signed saturating Accumulate of Unsigned value.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vuqaddq_s64)
#[target_feature(enable = "neon")]
pub fn vuqaddq_s64(a: int64x2_t, b: uint64x2_t) -> int64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L28153).
