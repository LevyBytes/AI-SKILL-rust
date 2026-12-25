# SVE: absolute greater comparisons with `svacge` and `svacgt`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svacge`

```rust
/// Absolute compare greater than or equal to
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svacge[_f32])
#[target_feature(enable = "sve")]
pub fn svacge_f32(pg: svbool_t, op1: svfloat32_t, op2: svfloat32_t) -> svbool_t;

/// Absolute compare greater than or equal to
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svacge[_n_f32])
#[target_feature(enable = "sve")]
pub fn svacge_n_f32(pg: svbool_t, op1: svfloat32_t, op2: f32) -> svbool_t;

/// Absolute compare greater than or equal to
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svacge[_f64])
#[target_feature(enable = "sve")]
pub fn svacge_f64(pg: svbool_t, op1: svfloat64_t, op2: svfloat64_t) -> svbool_t;

/// Absolute compare greater than or equal to
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svacge[_n_f64])
#[target_feature(enable = "sve")]
pub fn svacge_n_f64(pg: svbool_t, op1: svfloat64_t, op2: f64) -> svbool_t;
```

## `svacgt`

```rust
/// Absolute compare greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svacgt[_f32])
#[target_feature(enable = "sve")]
pub fn svacgt_f32(pg: svbool_t, op1: svfloat32_t, op2: svfloat32_t) -> svbool_t;

/// Absolute compare greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svacgt[_n_f32])
#[target_feature(enable = "sve")]
pub fn svacgt_n_f32(pg: svbool_t, op1: svfloat32_t, op2: f32) -> svbool_t;

/// Absolute compare greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svacgt[_f64])
#[target_feature(enable = "sve")]
pub fn svacgt_f64(pg: svbool_t, op1: svfloat64_t, op2: svfloat64_t) -> svbool_t;

/// Absolute compare greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svacgt[_n_f64])
#[target_feature(enable = "sve")]
pub fn svacgt_n_f64(pg: svbool_t, op1: svfloat64_t, op2: f64) -> svbool_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L789).
