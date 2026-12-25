# SVE: rounding to nearest with `svrintn` and `svrinta`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svrintn`

```rust
/// Round to nearest, ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrintn[_f32]_m)
#[target_feature(enable = "sve")]
pub fn svrintn_f32_m(inactive: svfloat32_t, pg: svbool_t, op: svfloat32_t) -> svfloat32_t;

/// Round to nearest, ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrintn[_f32]_x)
#[target_feature(enable = "sve")]
pub fn svrintn_f32_x(pg: svbool_t, op: svfloat32_t) -> svfloat32_t;

/// Round to nearest, ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrintn[_f32]_z)
#[target_feature(enable = "sve")]
pub fn svrintn_f32_z(pg: svbool_t, op: svfloat32_t) -> svfloat32_t;

/// Round to nearest, ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrintn[_f64]_m)
#[target_feature(enable = "sve")]
pub fn svrintn_f64_m(inactive: svfloat64_t, pg: svbool_t, op: svfloat64_t) -> svfloat64_t;

/// Round to nearest, ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrintn[_f64]_x)
#[target_feature(enable = "sve")]
pub fn svrintn_f64_x(pg: svbool_t, op: svfloat64_t) -> svfloat64_t;

/// Round to nearest, ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrintn[_f64]_z)
#[target_feature(enable = "sve")]
pub fn svrintn_f64_z(pg: svbool_t, op: svfloat64_t) -> svfloat64_t;
```

## `svrinta`

```rust
/// Round to nearest, ties away from zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrinta[_f32]_m)
#[target_feature(enable = "sve")]
pub fn svrinta_f32_m(inactive: svfloat32_t, pg: svbool_t, op: svfloat32_t) -> svfloat32_t;

/// Round to nearest, ties away from zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrinta[_f32]_x)
#[target_feature(enable = "sve")]
pub fn svrinta_f32_x(pg: svbool_t, op: svfloat32_t) -> svfloat32_t;

/// Round to nearest, ties away from zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrinta[_f32]_z)
#[target_feature(enable = "sve")]
pub fn svrinta_f32_z(pg: svbool_t, op: svfloat32_t) -> svfloat32_t;

/// Round to nearest, ties away from zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrinta[_f64]_m)
#[target_feature(enable = "sve")]
pub fn svrinta_f64_m(inactive: svfloat64_t, pg: svbool_t, op: svfloat64_t) -> svfloat64_t;

/// Round to nearest, ties away from zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrinta[_f64]_x)
#[target_feature(enable = "sve")]
pub fn svrinta_f64_x(pg: svbool_t, op: svfloat64_t) -> svfloat64_t;

/// Round to nearest, ties away from zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrinta[_f64]_z)
#[target_feature(enable = "sve")]
pub fn svrinta_f64_z(pg: svbool_t, op: svfloat64_t) -> svfloat64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L35934).
