# SVE: multiply-add, addend first, with `svmla` on `u32`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svmla`

```rust
/// Multiply-add, addend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmla[_u32]_m)
#[target_feature(enable = "sve")]
pub fn svmla_u32_m(
    pg: svbool_t,
    op1: svuint32_t,
    op2: svuint32_t,
    op3: svuint32_t,
) -> svuint32_t;

/// Multiply-add, addend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmla[_n_u32]_m)
#[target_feature(enable = "sve")]
pub fn svmla_n_u32_m(
    pg: svbool_t,
    op1: svuint32_t,
    op2: svuint32_t,
    op3: u32,
) -> svuint32_t;

/// Multiply-add, addend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmla[_u32]_x)
#[target_feature(enable = "sve")]
pub fn svmla_u32_x(
    pg: svbool_t,
    op1: svuint32_t,
    op2: svuint32_t,
    op3: svuint32_t,
) -> svuint32_t;

/// Multiply-add, addend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmla[_n_u32]_x)
#[target_feature(enable = "sve")]
pub fn svmla_n_u32_x(
    pg: svbool_t,
    op1: svuint32_t,
    op2: svuint32_t,
    op3: u32,
) -> svuint32_t;
```

```rust
/// Multiply-add, addend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmla[_u32]_z)
#[target_feature(enable = "sve")]
pub fn svmla_u32_z(
    pg: svbool_t,
    op1: svuint32_t,
    op2: svuint32_t,
    op3: svuint32_t,
) -> svuint32_t;

/// Multiply-add, addend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmla[_n_u32]_z)
#[target_feature(enable = "sve")]
pub fn svmla_n_u32_z(
    pg: svbool_t,
    op1: svuint32_t,
    op2: svuint32_t,
    op3: u32,
) -> svuint32_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L26578).
