# SVE2: converting top elements between `f32` and `f64` with `svcvtlt` and `svcvtnt`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svcvtlt`

```rust
/// Up convert long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvtlt_f64[_f32]_m)
#[target_feature(enable = "sve,sve2")]
pub fn svcvtlt_f64_f32_m(
    inactive: svfloat64_t,
    pg: svbool_t,
    op: svfloat32_t,
) -> svfloat64_t;

/// Up convert long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvtlt_f64[_f32]_x)
#[target_feature(enable = "sve,sve2")]
pub fn svcvtlt_f64_f32_x(pg: svbool_t, op: svfloat32_t) -> svfloat64_t;
```

## `svcvtnt`

```rust
/// Down convert and narrow (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvtnt_f32[_f64]_m)
#[target_feature(enable = "sve,sve2")]
pub fn svcvtnt_f32_f64_m(even: svfloat32_t, pg: svbool_t, op: svfloat64_t) -> svfloat32_t;

/// Down convert and narrow (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcvtnt_f32[_f64]_x)
#[target_feature(enable = "sve,sve2")]
pub fn svcvtnt_f32_f64_x(even: svfloat32_t, pg: svbool_t, op: svfloat64_t) -> svfloat32_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L3479).
