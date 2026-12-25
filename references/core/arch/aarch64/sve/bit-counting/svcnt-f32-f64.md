# SVE: counting set bits with `svcnt` on `f32` and `f64`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svcnt`

```rust
/// Count nonzero bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnt[_f32]_m)
#[target_feature(enable = "sve")]
pub fn svcnt_f32_m(inactive: svuint32_t, pg: svbool_t, op: svfloat32_t) -> svuint32_t;

/// Count nonzero bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnt[_f32]_x)
#[target_feature(enable = "sve")]
pub fn svcnt_f32_x(pg: svbool_t, op: svfloat32_t) -> svuint32_t;

/// Count nonzero bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnt[_f32]_z)
#[target_feature(enable = "sve")]
pub fn svcnt_f32_z(pg: svbool_t, op: svfloat32_t) -> svuint32_t;

/// Count nonzero bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnt[_f64]_m)
#[target_feature(enable = "sve")]
pub fn svcnt_f64_m(inactive: svuint64_t, pg: svbool_t, op: svfloat64_t) -> svuint64_t;

/// Count nonzero bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnt[_f64]_x)
#[target_feature(enable = "sve")]
pub fn svcnt_f64_x(pg: svbool_t, op: svfloat64_t) -> svuint64_t;

/// Count nonzero bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnt[_f64]_z)
#[target_feature(enable = "sve")]
pub fn svcnt_f64_z(pg: svbool_t, op: svfloat64_t) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L6815).
