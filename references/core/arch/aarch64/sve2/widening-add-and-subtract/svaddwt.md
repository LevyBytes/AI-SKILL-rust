# SVE2: wide addition of top elements with `svaddwt`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svaddwt`

```rust
/// Add wide (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaddwt[_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svaddwt_s16(op1: svint16_t, op2: svint8_t) -> svint16_t;

/// Add wide (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaddwt[_n_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svaddwt_n_s16(op1: svint16_t, op2: i8) -> svint16_t;

/// Add wide (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaddwt[_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svaddwt_s32(op1: svint32_t, op2: svint16_t) -> svint32_t;

/// Add wide (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaddwt[_n_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svaddwt_n_s32(op1: svint32_t, op2: i16) -> svint32_t;

/// Add wide (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaddwt[_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svaddwt_s64(op1: svint64_t, op2: svint32_t) -> svint64_t;

/// Add wide (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaddwt[_n_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svaddwt_n_s64(op1: svint64_t, op2: i32) -> svint64_t;

/// Add wide (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaddwt[_u16])
#[target_feature(enable = "sve,sve2")]
pub fn svaddwt_u16(op1: svuint16_t, op2: svuint8_t) -> svuint16_t;

/// Add wide (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaddwt[_n_u16])
#[target_feature(enable = "sve,sve2")]
pub fn svaddwt_n_u16(op1: svuint16_t, op2: u8) -> svuint16_t;
```

```rust
/// Add wide (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaddwt[_u32])
#[target_feature(enable = "sve,sve2")]
pub fn svaddwt_u32(op1: svuint32_t, op2: svuint16_t) -> svuint32_t;

/// Add wide (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaddwt[_n_u32])
#[target_feature(enable = "sve,sve2")]
pub fn svaddwt_n_u32(op1: svuint32_t, op2: u16) -> svuint32_t;

/// Add wide (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaddwt[_u64])
#[target_feature(enable = "sve,sve2")]
pub fn svaddwt_u64(op1: svuint64_t, op2: svuint32_t) -> svuint64_t;

/// Add wide (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaddwt[_n_u64])
#[target_feature(enable = "sve,sve2")]
pub fn svaddwt_n_u64(op1: svuint64_t, op2: u32) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L1914).
