# SVE2: saturating rounding narrowing right shift with `svqrshrnb` and `svqrshrnt`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svqrshrnb`

```rust
/// Saturating rounding shift right narrow (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqrshrnb[_n_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svqrshrnb_n_s16<const IMM2: i32>(op1: svint16_t) -> svint8_t;

/// Saturating rounding shift right narrow (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqrshrnb[_n_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svqrshrnb_n_s32<const IMM2: i32>(op1: svint32_t) -> svint16_t;

/// Saturating rounding shift right narrow (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqrshrnb[_n_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svqrshrnb_n_s64<const IMM2: i32>(op1: svint64_t) -> svint32_t;

/// Saturating rounding shift right narrow (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqrshrnb[_n_u16])
#[target_feature(enable = "sve,sve2")]
pub fn svqrshrnb_n_u16<const IMM2: i32>(op1: svuint16_t) -> svuint8_t;

/// Saturating rounding shift right narrow (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqrshrnb[_n_u32])
#[target_feature(enable = "sve,sve2")]
pub fn svqrshrnb_n_u32<const IMM2: i32>(op1: svuint32_t) -> svuint16_t;

/// Saturating rounding shift right narrow (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqrshrnb[_n_u64])
#[target_feature(enable = "sve,sve2")]
pub fn svqrshrnb_n_u64<const IMM2: i32>(op1: svuint64_t) -> svuint32_t;
```

## `svqrshrnt`

```rust
/// Saturating rounding shift right narrow (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqrshrnt[_n_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svqrshrnt_n_s16<const IMM2: i32>(even: svint8_t, op1: svint16_t) -> svint8_t;

/// Saturating rounding shift right narrow (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqrshrnt[_n_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svqrshrnt_n_s32<const IMM2: i32>(even: svint16_t, op1: svint32_t) -> svint16_t;

/// Saturating rounding shift right narrow (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqrshrnt[_n_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svqrshrnt_n_s64<const IMM2: i32>(even: svint32_t, op1: svint64_t) -> svint32_t;

/// Saturating rounding shift right narrow (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqrshrnt[_n_u16])
#[target_feature(enable = "sve,sve2")]
pub fn svqrshrnt_n_u16<const IMM2: i32>(even: svuint8_t, op1: svuint16_t) -> svuint8_t;

/// Saturating rounding shift right narrow (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqrshrnt[_n_u32])
#[target_feature(enable = "sve,sve2")]
pub fn svqrshrnt_n_u32<const IMM2: i32>(even: svuint16_t, op1: svuint32_t) -> svuint16_t;

/// Saturating rounding shift right narrow (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqrshrnt[_n_u64])
#[target_feature(enable = "sve,sve2")]
pub fn svqrshrnt_n_u64<const IMM2: i32>(even: svuint32_t, op1: svuint64_t) -> svuint32_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L14107).
