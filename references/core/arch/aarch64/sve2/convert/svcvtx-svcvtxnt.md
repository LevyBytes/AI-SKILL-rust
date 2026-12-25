# SVE2: narrowing `f64` to `f32` with rounding to odd, `svcvtx` and `svcvtxnt`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svcvtx`

```rust
/// Down convert, rounding to odd
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvtx_f32[_f64]_m)
#[target_feature(enable = "sve,sve2")]
pub fn svcvtx_f32_f64_m(
    inactive: svfloat32_t,
    pg: svbool_t,
    op: svfloat64_t,
) -> svfloat32_t;

/// Down convert, rounding to odd
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvtx_f32[_f64]_x)
#[target_feature(enable = "sve,sve2")]
pub fn svcvtx_f32_f64_x(pg: svbool_t, op: svfloat64_t) -> svfloat32_t;

/// Down convert, rounding to odd
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvtx_f32[_f64]_z)
#[target_feature(enable = "sve,sve2")]
pub fn svcvtx_f32_f64_z(pg: svbool_t, op: svfloat64_t) -> svfloat32_t;
```

## `svcvtxnt`

```rust
/// Down convert, rounding to odd (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvtxnt_f32[_f64]_m)
#[target_feature(enable = "sve,sve2")]
pub fn svcvtxnt_f32_f64_m(even: svfloat32_t, pg: svbool_t, op: svfloat64_t) -> svfloat32_t;

/// Down convert, rounding to odd (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvtxnt_f32[_f64]_x)
#[target_feature(enable = "sve,sve2")]
pub fn svcvtxnt_f32_f64_x(even: svfloat32_t, pg: svbool_t, op: svfloat64_t) -> svfloat32_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L3524).
