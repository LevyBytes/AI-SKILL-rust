# SVE2: absolute difference and accumulate with `svaba` on `s8` to `s64` and `u8` to `u64`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svaba` on `s8` to `s64`

```rust
/// Absolute difference and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaba[_s8])
#[target_feature(enable = "sve,sve2")]
pub fn svaba_s8(op1: svint8_t, op2: svint8_t, op3: svint8_t) -> svint8_t;

/// Absolute difference and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaba[_n_s8])
#[target_feature(enable = "sve,sve2")]
pub fn svaba_n_s8(op1: svint8_t, op2: svint8_t, op3: i8) -> svint8_t;

/// Absolute difference and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaba[_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svaba_s16(op1: svint16_t, op2: svint16_t, op3: svint16_t) -> svint16_t;

/// Absolute difference and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaba[_n_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svaba_n_s16(op1: svint16_t, op2: svint16_t, op3: i16) -> svint16_t;

/// Absolute difference and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaba[_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svaba_s32(op1: svint32_t, op2: svint32_t, op3: svint32_t) -> svint32_t;

/// Absolute difference and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaba[_n_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svaba_n_s32(op1: svint32_t, op2: svint32_t, op3: i32) -> svint32_t;

/// Absolute difference and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaba[_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svaba_s64(op1: svint64_t, op2: svint64_t, op3: svint64_t) -> svint64_t;

/// Absolute difference and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaba[_n_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svaba_n_s64(op1: svint64_t, op2: svint64_t, op3: i64) -> svint64_t;
```

## `svaba` on `u8` to `u64`

```rust
/// Absolute difference and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaba[_u8])
#[target_feature(enable = "sve,sve2")]
pub fn svaba_u8(op1: svuint8_t, op2: svuint8_t, op3: svuint8_t) -> svuint8_t;

/// Absolute difference and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaba[_n_u8])
#[target_feature(enable = "sve,sve2")]
pub fn svaba_n_u8(op1: svuint8_t, op2: svuint8_t, op3: u8) -> svuint8_t;

/// Absolute difference and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaba[_u16])
#[target_feature(enable = "sve,sve2")]
pub fn svaba_u16(op1: svuint16_t, op2: svuint16_t, op3: svuint16_t) -> svuint16_t;

/// Absolute difference and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaba[_n_u16])
#[target_feature(enable = "sve,sve2")]
pub fn svaba_n_u16(op1: svuint16_t, op2: svuint16_t, op3: u16) -> svuint16_t;

/// Absolute difference and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaba[_u32])
#[target_feature(enable = "sve,sve2")]
pub fn svaba_u32(op1: svuint32_t, op2: svuint32_t, op3: svuint32_t) -> svuint32_t;

/// Absolute difference and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaba[_n_u32])
#[target_feature(enable = "sve,sve2")]
pub fn svaba_n_u32(op1: svuint32_t, op2: svuint32_t, op3: u32) -> svuint32_t;

/// Absolute difference and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaba[_u64])
#[target_feature(enable = "sve,sve2")]
pub fn svaba_u64(op1: svuint64_t, op2: svuint64_t, op3: svuint64_t) -> svuint64_t;

/// Absolute difference and accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaba[_n_u64])
#[target_feature(enable = "sve,sve2")]
pub fn svaba_n_u64(op1: svuint64_t, op2: svuint64_t, op3: u64) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L21).
