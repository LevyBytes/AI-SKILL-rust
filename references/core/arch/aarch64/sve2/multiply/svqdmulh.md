# SVE2: saturating doubling multiplication, high half, with `svqdmulh`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svqdmulh`

```rust
/// Saturating doubling multiply high
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdmulh_lane[_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svqdmulh_lane_s16<const IMM_INDEX: i32>(
    op1: svint16_t,
    op2: svint16_t,
) -> svint16_t;

/// Saturating doubling multiply high
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdmulh_lane[_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svqdmulh_lane_s32<const IMM_INDEX: i32>(
    op1: svint32_t,
    op2: svint32_t,
) -> svint32_t;

/// Saturating doubling multiply high
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdmulh_lane[_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svqdmulh_lane_s64<const IMM_INDEX: i32>(
    op1: svint64_t,
    op2: svint64_t,
) -> svint64_t;

/// Saturating doubling multiply high
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdmulh[_s8])
#[target_feature(enable = "sve,sve2")]
pub fn svqdmulh_s8(op1: svint8_t, op2: svint8_t) -> svint8_t;

/// Saturating doubling multiply high
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdmulh[_n_s8])
#[target_feature(enable = "sve,sve2")]
pub fn svqdmulh_n_s8(op1: svint8_t, op2: i8) -> svint8_t;

/// Saturating doubling multiply high
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdmulh[_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svqdmulh_s16(op1: svint16_t, op2: svint16_t) -> svint16_t;
```

```rust
/// Saturating doubling multiply high
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdmulh[_n_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svqdmulh_n_s16(op1: svint16_t, op2: i16) -> svint16_t;

/// Saturating doubling multiply high
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdmulh[_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svqdmulh_s32(op1: svint32_t, op2: svint32_t) -> svint32_t;

/// Saturating doubling multiply high
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdmulh[_n_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svqdmulh_n_s32(op1: svint32_t, op2: i32) -> svint32_t;

/// Saturating doubling multiply high
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdmulh[_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svqdmulh_s64(op1: svint64_t, op2: svint64_t) -> svint64_t;

/// Saturating doubling multiply high
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdmulh[_n_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svqdmulh_n_s64(op1: svint64_t, op2: i64) -> svint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L12471).
