# SVE2: saturating doubling widening multiply-subtract of bottom by top elements with `svqdmlslbt`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svqdmlslbt`

```rust
/// Saturating doubling multiply-subtract long (bottom × top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdmlslbt[_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svqdmlslbt_s16(op1: svint16_t, op2: svint8_t, op3: svint8_t) -> svint16_t;

/// Saturating doubling multiply-subtract long (bottom × top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdmlslbt[_n_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svqdmlslbt_n_s16(op1: svint16_t, op2: svint8_t, op3: i8) -> svint16_t;

/// Saturating doubling multiply-subtract long (bottom × top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdmlslbt[_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svqdmlslbt_s32(op1: svint32_t, op2: svint16_t, op3: svint16_t) -> svint32_t;

/// Saturating doubling multiply-subtract long (bottom × top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdmlslbt[_n_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svqdmlslbt_n_s32(op1: svint32_t, op2: svint16_t, op3: i16) -> svint32_t;

/// Saturating doubling multiply-subtract long (bottom × top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdmlslbt[_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svqdmlslbt_s64(op1: svint64_t, op2: svint32_t, op3: svint32_t) -> svint64_t;

/// Saturating doubling multiply-subtract long (bottom × top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdmlslbt[_n_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svqdmlslbt_n_s64(op1: svint64_t, op2: svint32_t, op3: i32) -> svint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L12269).
