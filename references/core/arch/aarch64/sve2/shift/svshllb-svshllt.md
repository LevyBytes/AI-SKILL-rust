# SVE2: widening left shift with `svshllb` and `svshllt`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svshllb`

```rust
/// Shift left long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svshllb[_n_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svshllb_n_s16<const IMM2: i32>(op1: svint8_t) -> svint16_t;

/// Shift left long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svshllb[_n_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svshllb_n_s32<const IMM2: i32>(op1: svint16_t) -> svint32_t;

/// Shift left long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svshllb[_n_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svshllb_n_s64<const IMM2: i32>(op1: svint32_t) -> svint64_t;

/// Shift left long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svshllb[_n_u16])
#[target_feature(enable = "sve,sve2")]
pub fn svshllb_n_u16<const IMM2: i32>(op1: svuint8_t) -> svuint16_t;

/// Shift left long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svshllb[_n_u32])
#[target_feature(enable = "sve,sve2")]
pub fn svshllb_n_u32<const IMM2: i32>(op1: svuint16_t) -> svuint32_t;

/// Shift left long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svshllb[_n_u64])
#[target_feature(enable = "sve,sve2")]
pub fn svshllb_n_u64<const IMM2: i32>(op1: svuint32_t) -> svuint64_t;
```

## `svshllt`

```rust
/// Shift left long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svshllt[_n_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svshllt_n_s16<const IMM2: i32>(op1: svint8_t) -> svint16_t;

/// Shift left long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svshllt[_n_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svshllt_n_s32<const IMM2: i32>(op1: svint16_t) -> svint32_t;

/// Shift left long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svshllt[_n_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svshllt_n_s64<const IMM2: i32>(op1: svint32_t) -> svint64_t;

/// Shift left long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svshllt[_n_u16])
#[target_feature(enable = "sve,sve2")]
pub fn svshllt_n_u16<const IMM2: i32>(op1: svuint8_t) -> svuint16_t;

/// Shift left long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svshllt[_n_u32])
#[target_feature(enable = "sve,sve2")]
pub fn svshllt_n_u32<const IMM2: i32>(op1: svuint16_t) -> svuint32_t;

/// Shift left long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svshllt[_n_u64])
#[target_feature(enable = "sve,sve2")]
pub fn svshllt_n_u64<const IMM2: i32>(op1: svuint32_t) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L18622).
