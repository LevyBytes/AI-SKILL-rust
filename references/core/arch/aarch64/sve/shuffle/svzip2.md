# SVE: interleaving high halves with `svzip2`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svzip2`

```rust
/// Interleave elements from high halves of two inputs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svzip2_b16)
#[target_feature(enable = "sve")]
pub fn svzip2_b16(op1: svbool_t, op2: svbool_t) -> svbool_t;

/// Interleave elements from high halves of two inputs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svzip2_b32)
#[target_feature(enable = "sve")]
pub fn svzip2_b32(op1: svbool_t, op2: svbool_t) -> svbool_t;

/// Interleave elements from high halves of two inputs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svzip2_b64)
#[target_feature(enable = "sve")]
pub fn svzip2_b64(op1: svbool_t, op2: svbool_t) -> svbool_t;

/// Interleave elements from high halves of two inputs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svzip2[_f32])
#[target_feature(enable = "sve")]
pub fn svzip2_f32(op1: svfloat32_t, op2: svfloat32_t) -> svfloat32_t;

/// Interleave elements from high halves of two inputs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svzip2[_f64])
#[target_feature(enable = "sve")]
pub fn svzip2_f64(op1: svfloat64_t, op2: svfloat64_t) -> svfloat64_t;

/// Interleave elements from high halves of two inputs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svzip2[_s8])
#[target_feature(enable = "sve")]
pub fn svzip2_s8(op1: svint8_t, op2: svint8_t) -> svint8_t;

/// Interleave elements from high halves of two inputs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svzip2[_s16])
#[target_feature(enable = "sve")]
pub fn svzip2_s16(op1: svint16_t, op2: svint16_t) -> svint16_t;

/// Interleave elements from high halves of two inputs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svzip2[_s32])
#[target_feature(enable = "sve")]
pub fn svzip2_s32(op1: svint32_t, op2: svint32_t) -> svint32_t;
```

```rust
/// Interleave elements from high halves of two inputs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svzip2[_s64])
#[target_feature(enable = "sve")]
pub fn svzip2_s64(op1: svint64_t, op2: svint64_t) -> svint64_t;

/// Interleave elements from high halves of two inputs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svzip2[_u8])
#[target_feature(enable = "sve")]
pub fn svzip2_u8(op1: svuint8_t, op2: svuint8_t) -> svuint8_t;

/// Interleave elements from high halves of two inputs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svzip2[_u16])
#[target_feature(enable = "sve")]
pub fn svzip2_u16(op1: svuint16_t, op2: svuint16_t) -> svuint16_t;

/// Interleave elements from high halves of two inputs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svzip2[_u32])
#[target_feature(enable = "sve")]
pub fn svzip2_u32(op1: svuint32_t, op2: svuint32_t) -> svuint32_t;

/// Interleave elements from high halves of two inputs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svzip2[_u64])
#[target_feature(enable = "sve")]
pub fn svzip2_u64(op1: svuint64_t, op2: svuint64_t) -> svuint64_t;

/// Interleave elements from high halves of two inputs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svzip2[_b8])
#[target_feature(enable = "sve")]
pub fn svzip2_b8(op1: svbool_t, op2: svbool_t) -> svbool_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L44709).
