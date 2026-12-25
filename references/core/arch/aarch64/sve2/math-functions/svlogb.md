# SVE2: base 2 logarithm as an integer with `svlogb`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svlogb`

```rust
/// Base 2 logarithm as integer
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlogb[_f32]_m)
#[target_feature(enable = "sve,sve2")]
pub fn svlogb_f32_m(inactive: svint32_t, pg: svbool_t, op: svfloat32_t) -> svint32_t;

/// Base 2 logarithm as integer
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlogb[_f32]_x)
#[target_feature(enable = "sve,sve2")]
pub fn svlogb_f32_x(pg: svbool_t, op: svfloat32_t) -> svint32_t;

/// Base 2 logarithm as integer
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlogb[_f32]_z)
#[target_feature(enable = "sve,sve2")]
pub fn svlogb_f32_z(pg: svbool_t, op: svfloat32_t) -> svint32_t;

/// Base 2 logarithm as integer
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlogb[_f64]_m)
#[target_feature(enable = "sve,sve2")]
pub fn svlogb_f64_m(inactive: svint64_t, pg: svbool_t, op: svfloat64_t) -> svint64_t;

/// Base 2 logarithm as integer
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlogb[_f64]_x)
#[target_feature(enable = "sve,sve2")]
pub fn svlogb_f64_x(pg: svbool_t, op: svfloat64_t) -> svint64_t;

/// Base 2 logarithm as integer
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlogb[_f64]_z)
#[target_feature(enable = "sve,sve2")]
pub fn svlogb_f64_z(pg: svbool_t, op: svfloat64_t) -> svint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L8196).
