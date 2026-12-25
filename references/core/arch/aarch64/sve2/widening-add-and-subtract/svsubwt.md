# SVE2: wide subtraction of top elements with `svsubwt`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svsubwt`

```rust
/// Subtract wide (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsubwt[_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svsubwt_s16(op1: svint16_t, op2: svint8_t) -> svint16_t;

/// Subtract wide (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsubwt[_n_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svsubwt_n_s16(op1: svint16_t, op2: i8) -> svint16_t;

/// Subtract wide (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsubwt[_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svsubwt_s32(op1: svint32_t, op2: svint16_t) -> svint32_t;

/// Subtract wide (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsubwt[_n_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svsubwt_n_s32(op1: svint32_t, op2: i16) -> svint32_t;

/// Subtract wide (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsubwt[_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svsubwt_s64(op1: svint64_t, op2: svint32_t) -> svint64_t;

/// Subtract wide (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsubwt[_n_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svsubwt_n_s64(op1: svint64_t, op2: i32) -> svint64_t;

/// Subtract wide (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsubwt[_u16])
#[target_feature(enable = "sve,sve2")]
pub fn svsubwt_u16(op1: svuint16_t, op2: svuint8_t) -> svuint16_t;

/// Subtract wide (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsubwt[_n_u16])
#[target_feature(enable = "sve,sve2")]
pub fn svsubwt_n_u16(op1: svuint16_t, op2: u8) -> svuint16_t;
```

```rust
/// Subtract wide (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsubwt[_u32])
#[target_feature(enable = "sve,sve2")]
pub fn svsubwt_u32(op1: svuint32_t, op2: svuint16_t) -> svuint32_t;

/// Subtract wide (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsubwt[_n_u32])
#[target_feature(enable = "sve,sve2")]
pub fn svsubwt_n_u32(op1: svuint32_t, op2: u16) -> svuint32_t;

/// Subtract wide (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsubwt[_u64])
#[target_feature(enable = "sve,sve2")]
pub fn svsubwt_u64(op1: svuint64_t, op2: svuint32_t) -> svuint64_t;

/// Subtract wide (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsubwt[_n_u64])
#[target_feature(enable = "sve,sve2")]
pub fn svsubwt_n_u64(op1: svuint64_t, op2: u32) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L22064).
