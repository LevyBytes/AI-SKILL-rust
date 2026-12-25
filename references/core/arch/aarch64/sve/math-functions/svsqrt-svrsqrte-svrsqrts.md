# SVE: square roots with `svsqrt`, `svrsqrte` and `svrsqrts`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svsqrt`

```rust
/// Square root
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsqrt[_f32]_m)
#[target_feature(enable = "sve")]
pub fn svsqrt_f32_m(inactive: svfloat32_t, pg: svbool_t, op: svfloat32_t) -> svfloat32_t;

/// Square root
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsqrt[_f32]_x)
#[target_feature(enable = "sve")]
pub fn svsqrt_f32_x(pg: svbool_t, op: svfloat32_t) -> svfloat32_t;

/// Square root
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsqrt[_f32]_z)
#[target_feature(enable = "sve")]
pub fn svsqrt_f32_z(pg: svbool_t, op: svfloat32_t) -> svfloat32_t;

/// Square root
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsqrt[_f64]_m)
#[target_feature(enable = "sve")]
pub fn svsqrt_f64_m(inactive: svfloat64_t, pg: svbool_t, op: svfloat64_t) -> svfloat64_t;

/// Square root
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsqrt[_f64]_x)
#[target_feature(enable = "sve")]
pub fn svsqrt_f64_x(pg: svbool_t, op: svfloat64_t) -> svfloat64_t;

/// Square root
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsqrt[_f64]_z)
#[target_feature(enable = "sve")]
pub fn svsqrt_f64_z(pg: svbool_t, op: svfloat64_t) -> svfloat64_t;
```

## `svrsqrte`

```rust
/// Reciprocal square root estimate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrsqrte[_f32])
#[target_feature(enable = "sve")]
pub fn svrsqrte_f32(op: svfloat32_t) -> svfloat32_t;

/// Reciprocal square root estimate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrsqrte[_f64])
#[target_feature(enable = "sve")]
pub fn svrsqrte_f64(op: svfloat64_t) -> svfloat64_t;
```

## `svrsqrts`

```rust
/// Reciprocal square root step
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrsqrts[_f32])
#[target_feature(enable = "sve")]
pub fn svrsqrts_f32(op1: svfloat32_t, op2: svfloat32_t) -> svfloat32_t;

/// Reciprocal square root step
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrsqrts[_f64])
#[target_feature(enable = "sve")]
pub fn svrsqrts_f64(op1: svfloat64_t, op2: svfloat64_t) -> svfloat64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L36858).
