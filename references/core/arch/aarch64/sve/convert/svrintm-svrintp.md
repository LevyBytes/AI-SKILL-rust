# SVE: rounding down and up with `svrintm` and `svrintp`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svrintm`

```rust
/// Round towards -∞
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrintm[_f32]_m)
#[target_feature(enable = "sve")]
pub fn svrintm_f32_m(inactive: svfloat32_t, pg: svbool_t, op: svfloat32_t) -> svfloat32_t;

/// Round towards -∞
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrintm[_f32]_x)
#[target_feature(enable = "sve")]
pub fn svrintm_f32_x(pg: svbool_t, op: svfloat32_t) -> svfloat32_t;

/// Round towards -∞
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrintm[_f32]_z)
#[target_feature(enable = "sve")]
pub fn svrintm_f32_z(pg: svbool_t, op: svfloat32_t) -> svfloat32_t;

/// Round towards -∞
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrintm[_f64]_m)
#[target_feature(enable = "sve")]
pub fn svrintm_f64_m(inactive: svfloat64_t, pg: svbool_t, op: svfloat64_t) -> svfloat64_t;

/// Round towards -∞
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrintm[_f64]_x)
#[target_feature(enable = "sve")]
pub fn svrintm_f64_x(pg: svbool_t, op: svfloat64_t) -> svfloat64_t;

/// Round towards -∞
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrintm[_f64]_z)
#[target_feature(enable = "sve")]
pub fn svrintm_f64_z(pg: svbool_t, op: svfloat64_t) -> svfloat64_t;
```

## `svrintp`

```rust
/// Round towards +∞
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrintp[_f32]_m)
#[target_feature(enable = "sve")]
pub fn svrintp_f32_m(inactive: svfloat32_t, pg: svbool_t, op: svfloat32_t) -> svfloat32_t;

/// Round towards +∞
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrintp[_f32]_x)
#[target_feature(enable = "sve")]
pub fn svrintp_f32_x(pg: svbool_t, op: svfloat32_t) -> svfloat32_t;

/// Round towards +∞
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrintp[_f32]_z)
#[target_feature(enable = "sve")]
pub fn svrintp_f32_z(pg: svbool_t, op: svfloat32_t) -> svfloat32_t;

/// Round towards +∞
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrintp[_f64]_m)
#[target_feature(enable = "sve")]
pub fn svrintp_f64_m(inactive: svfloat64_t, pg: svbool_t, op: svfloat64_t) -> svfloat64_t;

/// Round towards +∞
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrintp[_f64]_x)
#[target_feature(enable = "sve")]
pub fn svrintp_f64_x(pg: svbool_t, op: svfloat64_t) -> svfloat64_t;

/// Round towards +∞
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrintp[_f64]_z)
#[target_feature(enable = "sve")]
pub fn svrintp_f64_z(pg: svbool_t, op: svfloat64_t) -> svfloat64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L35872).
