# SVE: converting floats to unsigned integers with `svcvt`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svcvt`

```rust
/// Floating-point convert
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvt_u32[_f32]_m)
#[target_feature(enable = "sve")]
pub fn svcvt_u32_f32_m(inactive: svuint32_t, pg: svbool_t, op: svfloat32_t) -> svuint32_t;

/// Floating-point convert
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvt_u32[_f32]_x)
#[target_feature(enable = "sve")]
pub fn svcvt_u32_f32_x(pg: svbool_t, op: svfloat32_t) -> svuint32_t;

/// Floating-point convert
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvt_u32[_f32]_z)
#[target_feature(enable = "sve")]
pub fn svcvt_u32_f32_z(pg: svbool_t, op: svfloat32_t) -> svuint32_t;

/// Floating-point convert
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvt_u64[_f64]_m)
#[target_feature(enable = "sve")]
pub fn svcvt_u64_f64_m(inactive: svuint64_t, pg: svbool_t, op: svfloat64_t) -> svuint64_t;

/// Floating-point convert
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvt_u64[_f64]_x)
#[target_feature(enable = "sve")]
pub fn svcvt_u64_f64_x(pg: svbool_t, op: svfloat64_t) -> svuint64_t;

/// Floating-point convert
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvt_u64[_f64]_z)
#[target_feature(enable = "sve")]
pub fn svcvt_u64_f64_z(pg: svbool_t, op: svfloat64_t) -> svuint64_t;

/// Floating-point convert
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvt_u32[_f64]_m)
#[target_feature(enable = "sve")]
pub fn svcvt_u32_f64_m(inactive: svuint32_t, pg: svbool_t, op: svfloat64_t) -> svuint32_t;

/// Floating-point convert
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvt_u32[_f64]_x)
#[target_feature(enable = "sve")]
pub fn svcvt_u32_f64_x(pg: svbool_t, op: svfloat64_t) -> svuint32_t;
```

```rust
/// Floating-point convert
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvt_u32[_f64]_z)
#[target_feature(enable = "sve")]
pub fn svcvt_u32_f64_z(pg: svbool_t, op: svfloat64_t) -> svuint32_t;

/// Floating-point convert
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvt_u64[_f32]_m)
#[target_feature(enable = "sve")]
pub fn svcvt_u64_f32_m(inactive: svuint64_t, pg: svbool_t, op: svfloat32_t) -> svuint64_t;

/// Floating-point convert
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvt_u64[_f32]_x)
#[target_feature(enable = "sve")]
pub fn svcvt_u64_f32_x(pg: svbool_t, op: svfloat32_t) -> svuint64_t;

/// Floating-point convert
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvt_u64[_f32]_z)
#[target_feature(enable = "sve")]
pub fn svcvt_u64_f32_z(pg: svbool_t, op: svfloat32_t) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L7987).
