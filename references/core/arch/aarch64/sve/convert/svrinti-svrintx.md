# SVE: rounding in the current mode with `svrinti` and `svrintx`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svrinti`

```rust
/// Round using current rounding mode (inexact)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrinti[_f32]_m)
#[target_feature(enable = "sve")]
pub fn svrinti_f32_m(inactive: svfloat32_t, pg: svbool_t, op: svfloat32_t) -> svfloat32_t;

/// Round using current rounding mode (inexact)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrinti[_f32]_x)
#[target_feature(enable = "sve")]
pub fn svrinti_f32_x(pg: svbool_t, op: svfloat32_t) -> svfloat32_t;

/// Round using current rounding mode (inexact)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrinti[_f32]_z)
#[target_feature(enable = "sve")]
pub fn svrinti_f32_z(pg: svbool_t, op: svfloat32_t) -> svfloat32_t;

/// Round using current rounding mode (inexact)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrinti[_f64]_m)
#[target_feature(enable = "sve")]
pub fn svrinti_f64_m(inactive: svfloat64_t, pg: svbool_t, op: svfloat64_t) -> svfloat64_t;

/// Round using current rounding mode (inexact)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrinti[_f64]_x)
#[target_feature(enable = "sve")]
pub fn svrinti_f64_x(pg: svbool_t, op: svfloat64_t) -> svfloat64_t;

/// Round using current rounding mode (inexact)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrinti[_f64]_z)
#[target_feature(enable = "sve")]
pub fn svrinti_f64_z(pg: svbool_t, op: svfloat64_t) -> svfloat64_t;
```

## `svrintx`

```rust
/// Round using current rounding mode (exact)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrintx[_f32]_m)
#[target_feature(enable = "sve")]
pub fn svrintx_f32_m(inactive: svfloat32_t, pg: svbool_t, op: svfloat32_t) -> svfloat32_t;

/// Round using current rounding mode (exact)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrintx[_f32]_x)
#[target_feature(enable = "sve")]
pub fn svrintx_f32_x(pg: svbool_t, op: svfloat32_t) -> svfloat32_t;

/// Round using current rounding mode (exact)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrintx[_f32]_z)
#[target_feature(enable = "sve")]
pub fn svrintx_f32_z(pg: svbool_t, op: svfloat32_t) -> svfloat32_t;

/// Round using current rounding mode (exact)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrintx[_f64]_m)
#[target_feature(enable = "sve")]
pub fn svrintx_f64_m(inactive: svfloat64_t, pg: svbool_t, op: svfloat64_t) -> svfloat64_t;

/// Round using current rounding mode (exact)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrintx[_f64]_x)
#[target_feature(enable = "sve")]
pub fn svrintx_f64_x(pg: svbool_t, op: svfloat64_t) -> svfloat64_t;

/// Round using current rounding mode (exact)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrintx[_f64]_z)
#[target_feature(enable = "sve")]
pub fn svrintx_f64_z(pg: svbool_t, op: svfloat64_t) -> svfloat64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L35810).
