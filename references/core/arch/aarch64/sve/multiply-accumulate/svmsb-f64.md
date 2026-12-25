# SVE: multiply-subtract, multiplicand first, with `svmsb` on `f64`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svmsb`

```rust
/// Multiply-subtract, multiplicand first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmsb[_f64]_m)
#[target_feature(enable = "sve")]
pub fn svmsb_f64_m(
    pg: svbool_t,
    op1: svfloat64_t,
    op2: svfloat64_t,
    op3: svfloat64_t,
) -> svfloat64_t;

/// Multiply-subtract, multiplicand first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmsb[_n_f64]_m)
#[target_feature(enable = "sve")]
pub fn svmsb_n_f64_m(
    pg: svbool_t,
    op1: svfloat64_t,
    op2: svfloat64_t,
    op3: f64,
) -> svfloat64_t;

/// Multiply-subtract, multiplicand first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmsb[_f64]_x)
#[target_feature(enable = "sve")]
pub fn svmsb_f64_x(
    pg: svbool_t,
    op1: svfloat64_t,
    op2: svfloat64_t,
    op3: svfloat64_t,
) -> svfloat64_t;

/// Multiply-subtract, multiplicand first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmsb[_n_f64]_x)
#[target_feature(enable = "sve")]
pub fn svmsb_n_f64_x(
    pg: svbool_t,
    op1: svfloat64_t,
    op2: svfloat64_t,
    op3: f64,
) -> svfloat64_t;
```

```rust
/// Multiply-subtract, multiplicand first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmsb[_f64]_z)
#[target_feature(enable = "sve")]
pub fn svmsb_f64_z(
    pg: svbool_t,
    op1: svfloat64_t,
    op2: svfloat64_t,
    op3: svfloat64_t,
) -> svfloat64_t;

/// Multiply-subtract, multiplicand first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmsb[_n_f64]_z)
#[target_feature(enable = "sve")]
pub fn svmsb_n_f64_z(
    pg: svbool_t,
    op1: svfloat64_t,
    op2: svfloat64_t,
    op3: f64,
) -> svfloat64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L27542).
