# SVE: extracting a window from two vectors with `svext`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svext`

```rust
/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svext[_f32])
#[target_feature(enable = "sve")]
pub fn svext_f32<const IMM3: i32>(op1: svfloat32_t, op2: svfloat32_t) -> svfloat32_t;

/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svext[_f64])
#[target_feature(enable = "sve")]
pub fn svext_f64<const IMM3: i32>(op1: svfloat64_t, op2: svfloat64_t) -> svfloat64_t;

/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svext[_s8])
#[target_feature(enable = "sve")]
pub fn svext_s8<const IMM3: i32>(op1: svint8_t, op2: svint8_t) -> svint8_t;

/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svext[_s16])
#[target_feature(enable = "sve")]
pub fn svext_s16<const IMM3: i32>(op1: svint16_t, op2: svint16_t) -> svint16_t;

/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svext[_s32])
#[target_feature(enable = "sve")]
pub fn svext_s32<const IMM3: i32>(op1: svint32_t, op2: svint32_t) -> svint32_t;

/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svext[_s64])
#[target_feature(enable = "sve")]
pub fn svext_s64<const IMM3: i32>(op1: svint64_t, op2: svint64_t) -> svint64_t;

/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svext[_u8])
#[target_feature(enable = "sve")]
pub fn svext_u8<const IMM3: i32>(op1: svuint8_t, op2: svuint8_t) -> svuint8_t;

/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svext[_u16])
#[target_feature(enable = "sve")]
pub fn svext_u16<const IMM3: i32>(op1: svuint16_t, op2: svuint16_t) -> svuint16_t;
```

```rust
/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svext[_u32])
#[target_feature(enable = "sve")]
pub fn svext_u32<const IMM3: i32>(op1: svuint32_t, op2: svuint32_t) -> svuint32_t;

/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svext[_u64])
#[target_feature(enable = "sve")]
pub fn svext_u64<const IMM3: i32>(op1: svuint64_t, op2: svuint64_t) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L10647).
