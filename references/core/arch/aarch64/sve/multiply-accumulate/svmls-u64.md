# SVE: multiply-subtract, minuend first, with `svmls` on `u64`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svmls`

```rust
/// Multiply-subtract, minuend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmls[_u64]_m)
#[target_feature(enable = "sve")]
pub fn svmls_u64_m(
    pg: svbool_t,
    op1: svuint64_t,
    op2: svuint64_t,
    op3: svuint64_t,
) -> svuint64_t;

/// Multiply-subtract, minuend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmls[_n_u64]_m)
#[target_feature(enable = "sve")]
pub fn svmls_n_u64_m(
    pg: svbool_t,
    op1: svuint64_t,
    op2: svuint64_t,
    op3: u64,
) -> svuint64_t;

/// Multiply-subtract, minuend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmls[_u64]_x)
#[target_feature(enable = "sve")]
pub fn svmls_u64_x(
    pg: svbool_t,
    op1: svuint64_t,
    op2: svuint64_t,
    op3: svuint64_t,
) -> svuint64_t;

/// Multiply-subtract, minuend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmls[_n_u64]_x)
#[target_feature(enable = "sve")]
pub fn svmls_n_u64_x(
    pg: svbool_t,
    op1: svuint64_t,
    op2: svuint64_t,
    op3: u64,
) -> svuint64_t;
```

```rust
/// Multiply-subtract, minuend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmls[_u64]_z)
#[target_feature(enable = "sve")]
pub fn svmls_u64_z(
    pg: svbool_t,
    op1: svuint64_t,
    op2: svuint64_t,
    op3: svuint64_t,
) -> svuint64_t;

/// Multiply-subtract, minuend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmls[_n_u64]_z)
#[target_feature(enable = "sve")]
pub fn svmls_n_u64_z(
    pg: svbool_t,
    op1: svuint64_t,
    op2: svuint64_t,
    op3: u64,
) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L27291).
