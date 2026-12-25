# SVE: negated multiply-subtract, minuend first, with `svnmls` on `f32`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svnmls`

```rust
/// Negated multiply-subtract, minuend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svnmls[_f32]_m)
#[target_feature(enable = "sve")]
pub fn svnmls_f32_m(
    pg: svbool_t,
    op1: svfloat32_t,
    op2: svfloat32_t,
    op3: svfloat32_t,
) -> svfloat32_t;

/// Negated multiply-subtract, minuend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svnmls[_n_f32]_m)
#[target_feature(enable = "sve")]
pub fn svnmls_n_f32_m(
    pg: svbool_t,
    op1: svfloat32_t,
    op2: svfloat32_t,
    op3: f32,
) -> svfloat32_t;

/// Negated multiply-subtract, minuend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svnmls[_f32]_x)
#[target_feature(enable = "sve")]
pub fn svnmls_f32_x(
    pg: svbool_t,
    op1: svfloat32_t,
    op2: svfloat32_t,
    op3: svfloat32_t,
) -> svfloat32_t;

/// Negated multiply-subtract, minuend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svnmls[_n_f32]_x)
#[target_feature(enable = "sve")]
pub fn svnmls_n_f32_x(
    pg: svbool_t,
    op1: svfloat32_t,
    op2: svfloat32_t,
    op3: f32,
) -> svfloat32_t;
```

```rust
/// Negated multiply-subtract, minuend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svnmls[_f32]_z)
#[target_feature(enable = "sve")]
pub fn svnmls_f32_z(
    pg: svbool_t,
    op1: svfloat32_t,
    op2: svfloat32_t,
    op3: svfloat32_t,
) -> svfloat32_t;

/// Negated multiply-subtract, minuend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svnmls[_n_f32]_z)
#[target_feature(enable = "sve")]
pub fn svnmls_n_f32_z(
    pg: svbool_t,
    op1: svfloat32_t,
    op2: svfloat32_t,
    op3: f32,
) -> svfloat32_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L29726).
