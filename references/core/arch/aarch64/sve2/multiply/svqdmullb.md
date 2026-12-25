# SVE2: saturating doubling widening multiplication of bottom elements with `svqdmullb`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svqdmullb`

```rust
/// Saturating doubling multiply long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdmullb_lane[_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svqdmullb_lane_s32<const IMM_INDEX: i32>(
    op1: svint16_t,
    op2: svint16_t,
) -> svint32_t;

/// Saturating doubling multiply long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdmullb_lane[_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svqdmullb_lane_s64<const IMM_INDEX: i32>(
    op1: svint32_t,
    op2: svint32_t,
) -> svint64_t;

/// Saturating doubling multiply long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdmullb[_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svqdmullb_s16(op1: svint8_t, op2: svint8_t) -> svint16_t;

/// Saturating doubling multiply long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdmullb[_n_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svqdmullb_n_s16(op1: svint8_t, op2: i8) -> svint16_t;

/// Saturating doubling multiply long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdmullb[_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svqdmullb_s32(op1: svint16_t, op2: svint16_t) -> svint32_t;

/// Saturating doubling multiply long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdmullb[_n_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svqdmullb_n_s32(op1: svint16_t, op2: i16) -> svint32_t;

/// Saturating doubling multiply long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdmullb[_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svqdmullb_s64(op1: svint32_t, op2: svint32_t) -> svint64_t;
```

```rust
/// Saturating doubling multiply long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdmullb[_n_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svqdmullb_n_s64(op1: svint32_t, op2: i32) -> svint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L12622).
