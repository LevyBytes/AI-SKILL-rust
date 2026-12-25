# SVE: concatenating even quadwords with `svuzp1q`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svuzp1q`

```rust
/// Concatenate even quadwords from two inputs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svuzp1q[_f32])
#[target_feature(enable = "sve,f64mm")]
pub fn svuzp1q_f32(op1: svfloat32_t, op2: svfloat32_t) -> svfloat32_t;

/// Concatenate even quadwords from two inputs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svuzp1q[_f64])
#[target_feature(enable = "sve,f64mm")]
pub fn svuzp1q_f64(op1: svfloat64_t, op2: svfloat64_t) -> svfloat64_t;

/// Concatenate even quadwords from two inputs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svuzp1q[_s8])
#[target_feature(enable = "sve,f64mm")]
pub fn svuzp1q_s8(op1: svint8_t, op2: svint8_t) -> svint8_t;

/// Concatenate even quadwords from two inputs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svuzp1q[_s16])
#[target_feature(enable = "sve,f64mm")]
pub fn svuzp1q_s16(op1: svint16_t, op2: svint16_t) -> svint16_t;

/// Concatenate even quadwords from two inputs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svuzp1q[_s32])
#[target_feature(enable = "sve,f64mm")]
pub fn svuzp1q_s32(op1: svint32_t, op2: svint32_t) -> svint32_t;

/// Concatenate even quadwords from two inputs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svuzp1q[_s64])
#[target_feature(enable = "sve,f64mm")]
pub fn svuzp1q_s64(op1: svint64_t, op2: svint64_t) -> svint64_t;

/// Concatenate even quadwords from two inputs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svuzp1q[_u8])
#[target_feature(enable = "sve,f64mm")]
pub fn svuzp1q_u8(op1: svuint8_t, op2: svuint8_t) -> svuint8_t;

/// Concatenate even quadwords from two inputs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svuzp1q[_u16])
#[target_feature(enable = "sve,f64mm")]
pub fn svuzp1q_u16(op1: svuint16_t, op2: svuint16_t) -> svuint16_t;
```

```rust
/// Concatenate even quadwords from two inputs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svuzp1q[_u32])
#[target_feature(enable = "sve,f64mm")]
pub fn svuzp1q_u32(op1: svuint32_t, op2: svuint32_t) -> svuint32_t;

/// Concatenate even quadwords from two inputs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svuzp1q[_u64])
#[target_feature(enable = "sve,f64mm")]
pub fn svuzp1q_u64(op1: svuint64_t, op2: svuint64_t) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L43510).
