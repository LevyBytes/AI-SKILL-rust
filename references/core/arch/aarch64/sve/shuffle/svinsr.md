# SVE: shifting in a scalar with `svinsr`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svinsr`

```rust
/// Insert scalar in shifted vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svinsr[_n_f32])
#[target_feature(enable = "sve")]
pub fn svinsr_n_f32(op1: svfloat32_t, op2: f32) -> svfloat32_t;

/// Insert scalar in shifted vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svinsr[_n_f64])
#[target_feature(enable = "sve")]
pub fn svinsr_n_f64(op1: svfloat64_t, op2: f64) -> svfloat64_t;

/// Insert scalar in shifted vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svinsr[_n_s8])
#[target_feature(enable = "sve")]
pub fn svinsr_n_s8(op1: svint8_t, op2: i8) -> svint8_t;

/// Insert scalar in shifted vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svinsr[_n_s16])
#[target_feature(enable = "sve")]
pub fn svinsr_n_s16(op1: svint16_t, op2: i16) -> svint16_t;

/// Insert scalar in shifted vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svinsr[_n_s32])
#[target_feature(enable = "sve")]
pub fn svinsr_n_s32(op1: svint32_t, op2: i32) -> svint32_t;

/// Insert scalar in shifted vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svinsr[_n_s64])
#[target_feature(enable = "sve")]
pub fn svinsr_n_s64(op1: svint64_t, op2: i64) -> svint64_t;

/// Insert scalar in shifted vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svinsr[_n_u8])
#[target_feature(enable = "sve")]
pub fn svinsr_n_u8(op1: svuint8_t, op2: u8) -> svuint8_t;

/// Insert scalar in shifted vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svinsr[_n_u16])
#[target_feature(enable = "sve")]
pub fn svinsr_n_u16(op1: svuint16_t, op2: u16) -> svuint16_t;
```

```rust
/// Insert scalar in shifted vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svinsr[_n_u32])
#[target_feature(enable = "sve")]
pub fn svinsr_n_u32(op1: svuint32_t, op2: u32) -> svuint32_t;

/// Insert scalar in shifted vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svinsr[_n_u64])
#[target_feature(enable = "sve")]
pub fn svinsr_n_u64(op1: svuint64_t, op2: u64) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L11501).
