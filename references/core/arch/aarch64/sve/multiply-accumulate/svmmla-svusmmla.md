# SVE: matrix multiply-accumulate with `svmmla` and `svusmmla`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svmmla`

```rust
/// Matrix multiply-accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmmla[_f32])
#[target_feature(enable = "sve,f32mm")]
pub fn svmmla_f32(op1: svfloat32_t, op2: svfloat32_t, op3: svfloat32_t) -> svfloat32_t;

/// Matrix multiply-accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmmla[_f64])
#[target_feature(enable = "sve,f64mm")]
pub fn svmmla_f64(op1: svfloat64_t, op2: svfloat64_t, op3: svfloat64_t) -> svfloat64_t;

/// Matrix multiply-accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmmla[_s32])
#[target_feature(enable = "sve,i8mm")]
pub fn svmmla_s32(op1: svint32_t, op2: svint8_t, op3: svint8_t) -> svint32_t;

/// Matrix multiply-accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmmla[_u32])
#[target_feature(enable = "sve,i8mm")]
pub fn svmmla_u32(op1: svuint32_t, op2: svuint8_t, op3: svuint8_t) -> svuint32_t;
```

## `svusmmla`

```rust
/// Matrix multiply-accumulate (unsigned × signed)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svusmmla[_s32])
#[target_feature(enable = "sve,i8mm")]
pub fn svusmmla_s32(op1: svint32_t, op2: svuint8_t, op3: svint8_t) -> svint32_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L27397).
