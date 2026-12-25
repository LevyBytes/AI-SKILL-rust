# SVE: trigonometric approximation steps with `svtsmul`, `svtmad` and `svtssel`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svtsmul`

```rust
/// Trigonometric starting value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtsmul[_f32])
#[target_feature(enable = "sve")]
pub fn svtsmul_f32(op1: svfloat32_t, op2: svuint32_t) -> svfloat32_t;

/// Trigonometric starting value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtsmul[_f64])
#[target_feature(enable = "sve")]
pub fn svtsmul_f64(op1: svfloat64_t, op2: svuint64_t) -> svfloat64_t;
```

## `svtmad`

```rust
/// Trigonometric multiply-add coefficient
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtmad[_f32])
#[target_feature(enable = "sve")]
pub fn svtmad_f32<const IMM3: i32>(op1: svfloat32_t, op2: svfloat32_t) -> svfloat32_t;

/// Trigonometric multiply-add coefficient
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtmad[_f64])
#[target_feature(enable = "sve")]
pub fn svtmad_f64<const IMM3: i32>(op1: svfloat64_t, op2: svfloat64_t) -> svfloat64_t;
```

## `svtssel`

```rust
/// Trigonometric select coefficient
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtssel[_f32])
#[target_feature(enable = "sve")]
pub fn svtssel_f32(op1: svfloat32_t, op2: svuint32_t) -> svfloat32_t;

/// Trigonometric select coefficient
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtssel[_f64])
#[target_feature(enable = "sve")]
pub fn svtssel_f64(op1: svfloat64_t, op2: svuint64_t) -> svfloat64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L42779).
