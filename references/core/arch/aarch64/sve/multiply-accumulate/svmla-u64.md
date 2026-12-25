# SVE: multiply-add, addend first, with `svmla` on `u64`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svmla`

```rust
/// Multiply-add, addend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmla[_u64]_m)
#[target_feature(enable = "sve")]
pub fn svmla_u64_m(
    pg: svbool_t,
    op1: svuint64_t,
    op2: svuint64_t,
    op3: svuint64_t,
) -> svuint64_t;

/// Multiply-add, addend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmla[_n_u64]_m)
#[target_feature(enable = "sve")]
pub fn svmla_n_u64_m(
    pg: svbool_t,
    op1: svuint64_t,
    op2: svuint64_t,
    op3: u64,
) -> svuint64_t;

/// Multiply-add, addend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmla[_u64]_x)
#[target_feature(enable = "sve")]
pub fn svmla_u64_x(
    pg: svbool_t,
    op1: svuint64_t,
    op2: svuint64_t,
    op3: svuint64_t,
) -> svuint64_t;

/// Multiply-add, addend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmla[_n_u64]_x)
#[target_feature(enable = "sve")]
pub fn svmla_n_u64_x(
    pg: svbool_t,
    op1: svuint64_t,
    op2: svuint64_t,
    op3: u64,
) -> svuint64_t;
```

```rust
/// Multiply-add, addend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmla[_u64]_z)
#[target_feature(enable = "sve")]
pub fn svmla_u64_z(
    pg: svbool_t,
    op1: svuint64_t,
    op2: svuint64_t,
    op3: svuint64_t,
) -> svuint64_t;

/// Multiply-add, addend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmla[_n_u64]_z)
#[target_feature(enable = "sve")]
pub fn svmla_n_u64_z(
    pg: svbool_t,
    op1: svuint64_t,
    op2: svuint64_t,
    op3: u64,
) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L26632).
