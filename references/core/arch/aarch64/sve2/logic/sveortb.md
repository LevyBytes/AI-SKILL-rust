# SVE2: interleaving exclusive OR, top with bottom, with `sveortb` on `s8` to `s64` and `u8` to `u64`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `sveortb` on `s8` to `s64`

```rust
/// Interleaving exclusive OR (top, bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/sveortb[_s8])
#[target_feature(enable = "sve,sve2")]
pub fn sveortb_s8(even: svint8_t, op1: svint8_t, op2: svint8_t) -> svint8_t;

/// Interleaving exclusive OR (top, bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/sveortb[_n_s8])
#[target_feature(enable = "sve,sve2")]
pub fn sveortb_n_s8(even: svint8_t, op1: svint8_t, op2: i8) -> svint8_t;

/// Interleaving exclusive OR (top, bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/sveortb[_s16])
#[target_feature(enable = "sve,sve2")]
pub fn sveortb_s16(even: svint16_t, op1: svint16_t, op2: svint16_t) -> svint16_t;

/// Interleaving exclusive OR (top, bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/sveortb[_n_s16])
#[target_feature(enable = "sve,sve2")]
pub fn sveortb_n_s16(even: svint16_t, op1: svint16_t, op2: i16) -> svint16_t;

/// Interleaving exclusive OR (top, bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/sveortb[_s32])
#[target_feature(enable = "sve,sve2")]
pub fn sveortb_s32(even: svint32_t, op1: svint32_t, op2: svint32_t) -> svint32_t;

/// Interleaving exclusive OR (top, bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/sveortb[_n_s32])
#[target_feature(enable = "sve,sve2")]
pub fn sveortb_n_s32(even: svint32_t, op1: svint32_t, op2: i32) -> svint32_t;

/// Interleaving exclusive OR (top, bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/sveortb[_s64])
#[target_feature(enable = "sve,sve2")]
pub fn sveortb_s64(even: svint64_t, op1: svint64_t, op2: svint64_t) -> svint64_t;

/// Interleaving exclusive OR (top, bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/sveortb[_n_s64])
#[target_feature(enable = "sve,sve2")]
pub fn sveortb_n_s64(even: svint64_t, op1: svint64_t, op2: i64) -> svint64_t;
```

## `sveortb` on `u8` to `u64`

```rust
/// Interleaving exclusive OR (top, bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/sveortb[_u8])
#[target_feature(enable = "sve,sve2")]
pub fn sveortb_u8(even: svuint8_t, op1: svuint8_t, op2: svuint8_t) -> svuint8_t;

/// Interleaving exclusive OR (top, bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/sveortb[_n_u8])
#[target_feature(enable = "sve,sve2")]
pub fn sveortb_n_u8(even: svuint8_t, op1: svuint8_t, op2: u8) -> svuint8_t;

/// Interleaving exclusive OR (top, bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/sveortb[_u16])
#[target_feature(enable = "sve,sve2")]
pub fn sveortb_u16(even: svuint16_t, op1: svuint16_t, op2: svuint16_t) -> svuint16_t;

/// Interleaving exclusive OR (top, bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/sveortb[_n_u16])
#[target_feature(enable = "sve,sve2")]
pub fn sveortb_n_u16(even: svuint16_t, op1: svuint16_t, op2: u16) -> svuint16_t;

/// Interleaving exclusive OR (top, bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/sveortb[_u32])
#[target_feature(enable = "sve,sve2")]
pub fn sveortb_u32(even: svuint32_t, op1: svuint32_t, op2: svuint32_t) -> svuint32_t;

/// Interleaving exclusive OR (top, bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/sveortb[_n_u32])
#[target_feature(enable = "sve,sve2")]
pub fn sveortb_n_u32(even: svuint32_t, op1: svuint32_t, op2: u32) -> svuint32_t;

/// Interleaving exclusive OR (top, bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/sveortb[_u64])
#[target_feature(enable = "sve,sve2")]
pub fn sveortb_u64(even: svuint64_t, op1: svuint64_t, op2: svuint64_t) -> svuint64_t;

/// Interleaving exclusive OR (top, bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/sveortb[_n_u64])
#[target_feature(enable = "sve,sve2")]
pub fn sveortb_n_u64(even: svuint64_t, op1: svuint64_t, op2: u64) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L3897).
