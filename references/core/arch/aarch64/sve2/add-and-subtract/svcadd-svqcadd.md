# SVE2: complex integer addition with `svcadd` and `svqcadd`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svcadd`

```rust
/// Complex add with rotate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcadd[_s8])
#[target_feature(enable = "sve,sve2")]
pub fn svcadd_s8<const IMM_ROTATION: i32>(op1: svint8_t, op2: svint8_t) -> svint8_t;

/// Complex add with rotate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcadd[_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svcadd_s16<const IMM_ROTATION: i32>(op1: svint16_t, op2: svint16_t) -> svint16_t;

/// Complex add with rotate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcadd[_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svcadd_s32<const IMM_ROTATION: i32>(op1: svint32_t, op2: svint32_t) -> svint32_t;

/// Complex add with rotate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcadd[_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svcadd_s64<const IMM_ROTATION: i32>(op1: svint64_t, op2: svint64_t) -> svint64_t;

/// Complex add with rotate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcadd[_u8])
#[target_feature(enable = "sve,sve2")]
pub fn svcadd_u8<const IMM_ROTATION: i32>(op1: svuint8_t, op2: svuint8_t) -> svuint8_t;

/// Complex add with rotate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcadd[_u16])
#[target_feature(enable = "sve,sve2")]
pub fn svcadd_u16<const IMM_ROTATION: i32>(op1: svuint16_t, op2: svuint16_t) -> svuint16_t;

/// Complex add with rotate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcadd[_u32])
#[target_feature(enable = "sve,sve2")]
pub fn svcadd_u32<const IMM_ROTATION: i32>(op1: svuint32_t, op2: svuint32_t) -> svuint32_t;

/// Complex add with rotate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcadd[_u64])
#[target_feature(enable = "sve,sve2")]
pub fn svcadd_u64<const IMM_ROTATION: i32>(op1: svuint64_t, op2: svuint64_t) -> svuint64_t;
```

## `svqcadd`

```rust
/// Saturating complex add with rotate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqcadd[_s8])
#[target_feature(enable = "sve,sve2")]
pub fn svqcadd_s8<const IMM_ROTATION: i32>(op1: svint8_t, op2: svint8_t) -> svint8_t;

/// Saturating complex add with rotate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqcadd[_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svqcadd_s16<const IMM_ROTATION: i32>(op1: svint16_t, op2: svint16_t) -> svint16_t;

/// Saturating complex add with rotate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqcadd[_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svqcadd_s32<const IMM_ROTATION: i32>(op1: svint32_t, op2: svint32_t) -> svint32_t;

/// Saturating complex add with rotate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqcadd[_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svqcadd_s64<const IMM_ROTATION: i32>(op1: svint64_t, op2: svint64_t) -> svint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L3002).
