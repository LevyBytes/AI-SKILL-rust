# SVE: saturating subtraction with `svqsub` on `s8` to `s64` and `u8` to `u64`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svqsub` on `s8` to `s64`

```rust
/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqsub[_s8])
#[target_feature(enable = "sve")]
pub fn svqsub_s8(op1: svint8_t, op2: svint8_t) -> svint8_t;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqsub[_n_s8])
#[target_feature(enable = "sve")]
pub fn svqsub_n_s8(op1: svint8_t, op2: i8) -> svint8_t;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqsub[_s16])
#[target_feature(enable = "sve")]
pub fn svqsub_s16(op1: svint16_t, op2: svint16_t) -> svint16_t;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqsub[_n_s16])
#[target_feature(enable = "sve")]
pub fn svqsub_n_s16(op1: svint16_t, op2: i16) -> svint16_t;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqsub[_s32])
#[target_feature(enable = "sve")]
pub fn svqsub_s32(op1: svint32_t, op2: svint32_t) -> svint32_t;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqsub[_n_s32])
#[target_feature(enable = "sve")]
pub fn svqsub_n_s32(op1: svint32_t, op2: i32) -> svint32_t;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqsub[_s64])
#[target_feature(enable = "sve")]
pub fn svqsub_s64(op1: svint64_t, op2: svint64_t) -> svint64_t;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqsub[_n_s64])
#[target_feature(enable = "sve")]
pub fn svqsub_n_s64(op1: svint64_t, op2: i64) -> svint64_t;
```

## `svqsub` on `u8` to `u64`

```rust
/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqsub[_u8])
#[target_feature(enable = "sve")]
pub fn svqsub_u8(op1: svuint8_t, op2: svuint8_t) -> svuint8_t;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqsub[_n_u8])
#[target_feature(enable = "sve")]
pub fn svqsub_n_u8(op1: svuint8_t, op2: u8) -> svuint8_t;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqsub[_u16])
#[target_feature(enable = "sve")]
pub fn svqsub_u16(op1: svuint16_t, op2: svuint16_t) -> svuint16_t;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqsub[_n_u16])
#[target_feature(enable = "sve")]
pub fn svqsub_n_u16(op1: svuint16_t, op2: u16) -> svuint16_t;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqsub[_u32])
#[target_feature(enable = "sve")]
pub fn svqsub_u32(op1: svuint32_t, op2: svuint32_t) -> svuint32_t;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqsub[_n_u32])
#[target_feature(enable = "sve")]
pub fn svqsub_n_u32(op1: svuint32_t, op2: u32) -> svuint32_t;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqsub[_u64])
#[target_feature(enable = "sve")]
pub fn svqsub_u64(op1: svuint64_t, op2: svuint64_t) -> svuint64_t;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqsub[_n_u64])
#[target_feature(enable = "sve")]
pub fn svqsub_n_u64(op1: svuint64_t, op2: u64) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L33854).
