# SVE: converting floats to signed integers with `svcvt`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svcvt`

```rust
/// Floating-point convert
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvt_s32[_f32]_m)
#[target_feature(enable = "sve")]
pub fn svcvt_s32_f32_m(inactive: svint32_t, pg: svbool_t, op: svfloat32_t) -> svint32_t;

/// Floating-point convert
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvt_s32[_f32]_x)
#[target_feature(enable = "sve")]
pub fn svcvt_s32_f32_x(pg: svbool_t, op: svfloat32_t) -> svint32_t;

/// Floating-point convert
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvt_s32[_f32]_z)
#[target_feature(enable = "sve")]
pub fn svcvt_s32_f32_z(pg: svbool_t, op: svfloat32_t) -> svint32_t;

/// Floating-point convert
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvt_s64[_f64]_m)
#[target_feature(enable = "sve")]
pub fn svcvt_s64_f64_m(inactive: svint64_t, pg: svbool_t, op: svfloat64_t) -> svint64_t;

/// Floating-point convert
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvt_s64[_f64]_x)
#[target_feature(enable = "sve")]
pub fn svcvt_s64_f64_x(pg: svbool_t, op: svfloat64_t) -> svint64_t;

/// Floating-point convert
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvt_s64[_f64]_z)
#[target_feature(enable = "sve")]
pub fn svcvt_s64_f64_z(pg: svbool_t, op: svfloat64_t) -> svint64_t;

/// Floating-point convert
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvt_s32[_f64]_m)
#[target_feature(enable = "sve")]
pub fn svcvt_s32_f64_m(inactive: svint32_t, pg: svbool_t, op: svfloat64_t) -> svint32_t;

/// Floating-point convert
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvt_s32[_f64]_x)
#[target_feature(enable = "sve")]
pub fn svcvt_s32_f64_x(pg: svbool_t, op: svfloat64_t) -> svint32_t;
```

```rust
/// Floating-point convert
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvt_s32[_f64]_z)
#[target_feature(enable = "sve")]
pub fn svcvt_s32_f64_z(pg: svbool_t, op: svfloat64_t) -> svint32_t;

/// Floating-point convert
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvt_s64[_f32]_m)
#[target_feature(enable = "sve")]
pub fn svcvt_s64_f32_m(inactive: svint64_t, pg: svbool_t, op: svfloat32_t) -> svint64_t;

/// Floating-point convert
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvt_s64[_f32]_x)
#[target_feature(enable = "sve")]
pub fn svcvt_s64_f32_x(pg: svbool_t, op: svfloat32_t) -> svint64_t;

/// Floating-point convert
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvt_s64[_f32]_z)
#[target_feature(enable = "sve")]
pub fn svcvt_s64_f32_z(pg: svbool_t, op: svfloat32_t) -> svint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L7919).
