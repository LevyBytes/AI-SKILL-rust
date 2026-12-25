# SVE: absolute less comparisons with `svacle` and `svaclt`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svacle`

```rust
/// Absolute compare less than or equal to
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svacle[_f32])
#[target_feature(enable = "sve")]
pub fn svacle_f32(pg: svbool_t, op1: svfloat32_t, op2: svfloat32_t) -> svbool_t;

/// Absolute compare less than or equal to
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svacle[_n_f32])
#[target_feature(enable = "sve")]
pub fn svacle_n_f32(pg: svbool_t, op1: svfloat32_t, op2: f32) -> svbool_t;

/// Absolute compare less than or equal to
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svacle[_f64])
#[target_feature(enable = "sve")]
pub fn svacle_f64(pg: svbool_t, op1: svfloat64_t, op2: svfloat64_t) -> svbool_t;

/// Absolute compare less than or equal to
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svacle[_n_f64])
#[target_feature(enable = "sve")]
pub fn svacle_n_f64(pg: svbool_t, op1: svfloat64_t, op2: f64) -> svbool_t;
```

## `svaclt`

```rust
/// Absolute compare less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaclt[_f32])
#[target_feature(enable = "sve")]
pub fn svaclt_f32(pg: svbool_t, op1: svfloat32_t, op2: svfloat32_t) -> svbool_t;

/// Absolute compare less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaclt[_n_f32])
#[target_feature(enable = "sve")]
pub fn svaclt_n_f32(pg: svbool_t, op1: svfloat32_t, op2: f32) -> svbool_t;

/// Absolute compare less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaclt[_f64])
#[target_feature(enable = "sve")]
pub fn svaclt_f64(pg: svbool_t, op1: svfloat64_t, op2: svfloat64_t) -> svbool_t;

/// Absolute compare less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaclt[_n_f64])
#[target_feature(enable = "sve")]
pub fn svaclt_n_f64(pg: svbool_t, op1: svfloat64_t, op2: f64) -> svbool_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L877).
