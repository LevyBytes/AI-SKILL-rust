# SVE: reciprocals with `svrecpe`, `svrecps` and `svrecpx`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svrecpe`

```rust
/// Reciprocal estimate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrecpe[_f32])
#[target_feature(enable = "sve")]
pub fn svrecpe_f32(op: svfloat32_t) -> svfloat32_t;

/// Reciprocal estimate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrecpe[_f64])
#[target_feature(enable = "sve")]
pub fn svrecpe_f64(op: svfloat64_t) -> svfloat64_t;
```

## `svrecps`

```rust
/// Reciprocal step
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrecps[_f32])
#[target_feature(enable = "sve")]
pub fn svrecps_f32(op1: svfloat32_t, op2: svfloat32_t) -> svfloat32_t;

/// Reciprocal step
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrecps[_f64])
#[target_feature(enable = "sve")]
pub fn svrecps_f64(op1: svfloat64_t, op2: svfloat64_t) -> svfloat64_t;
```

## `svrecpx`

```rust
/// Reciprocal exponent
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrecpx[_f32]_m)
#[target_feature(enable = "sve")]
pub fn svrecpx_f32_m(inactive: svfloat32_t, pg: svbool_t, op: svfloat32_t) -> svfloat32_t;

/// Reciprocal exponent
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrecpx[_f32]_x)
#[target_feature(enable = "sve")]
pub fn svrecpx_f32_x(pg: svbool_t, op: svfloat32_t) -> svfloat32_t;

/// Reciprocal exponent
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrecpx[_f32]_z)
#[target_feature(enable = "sve")]
pub fn svrecpx_f32_z(pg: svbool_t, op: svfloat32_t) -> svfloat32_t;

/// Reciprocal exponent
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrecpx[_f64]_m)
#[target_feature(enable = "sve")]
pub fn svrecpx_f64_m(inactive: svfloat64_t, pg: svbool_t, op: svfloat64_t) -> svfloat64_t;

/// Reciprocal exponent
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrecpx[_f64]_x)
#[target_feature(enable = "sve")]
pub fn svrecpx_f64_x(pg: svbool_t, op: svfloat64_t) -> svfloat64_t;

/// Reciprocal exponent
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrecpx[_f64]_z)
#[target_feature(enable = "sve")]
pub fn svrecpx_f64_z(pg: svbool_t, op: svfloat64_t) -> svfloat64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L34308).
