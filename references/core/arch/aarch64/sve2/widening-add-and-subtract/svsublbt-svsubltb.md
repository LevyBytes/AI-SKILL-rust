# SVE2: long subtraction between bottom and top elements with `svsublbt` and `svsubltb`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svsublbt`

```rust
/// Subtract long (bottom - top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsublbt[_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svsublbt_s16(op1: svint8_t, op2: svint8_t) -> svint16_t;

/// Subtract long (bottom - top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsublbt[_n_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svsublbt_n_s16(op1: svint8_t, op2: i8) -> svint16_t;

/// Subtract long (bottom - top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsublbt[_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svsublbt_s32(op1: svint16_t, op2: svint16_t) -> svint32_t;

/// Subtract long (bottom - top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsublbt[_n_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svsublbt_n_s32(op1: svint16_t, op2: i16) -> svint32_t;

/// Subtract long (bottom - top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsublbt[_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svsublbt_s64(op1: svint32_t, op2: svint32_t) -> svint64_t;

/// Subtract long (bottom - top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsublbt[_n_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svsublbt_n_s64(op1: svint32_t, op2: i32) -> svint64_t;
```

## `svsubltb`

```rust
/// Subtract long (top - bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsubltb[_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svsubltb_s16(op1: svint8_t, op2: svint8_t) -> svint16_t;

/// Subtract long (top - bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsubltb[_n_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svsubltb_n_s16(op1: svint8_t, op2: i8) -> svint16_t;

/// Subtract long (top - bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsubltb[_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svsubltb_s32(op1: svint16_t, op2: svint16_t) -> svint32_t;

/// Subtract long (top - bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsubltb[_n_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svsubltb_n_s32(op1: svint16_t, op2: i16) -> svint32_t;

/// Subtract long (top - bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsubltb[_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svsubltb_s64(op1: svint32_t, op2: svint32_t) -> svint64_t;

/// Subtract long (top - bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsubltb[_n_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svsubltb_n_s64(op1: svint32_t, op2: i32) -> svint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L21650).
