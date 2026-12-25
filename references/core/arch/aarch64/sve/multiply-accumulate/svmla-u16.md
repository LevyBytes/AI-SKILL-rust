# SVE: multiply-add, addend first, with `svmla` on `u16`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svmla`

```rust
/// Multiply-add, addend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmla[_u16]_m)
#[target_feature(enable = "sve")]
pub fn svmla_u16_m(
    pg: svbool_t,
    op1: svuint16_t,
    op2: svuint16_t,
    op3: svuint16_t,
) -> svuint16_t;

/// Multiply-add, addend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmla[_n_u16]_m)
#[target_feature(enable = "sve")]
pub fn svmla_n_u16_m(
    pg: svbool_t,
    op1: svuint16_t,
    op2: svuint16_t,
    op3: u16,
) -> svuint16_t;

/// Multiply-add, addend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmla[_u16]_x)
#[target_feature(enable = "sve")]
pub fn svmla_u16_x(
    pg: svbool_t,
    op1: svuint16_t,
    op2: svuint16_t,
    op3: svuint16_t,
) -> svuint16_t;

/// Multiply-add, addend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmla[_n_u16]_x)
#[target_feature(enable = "sve")]
pub fn svmla_n_u16_x(
    pg: svbool_t,
    op1: svuint16_t,
    op2: svuint16_t,
    op3: u16,
) -> svuint16_t;
```

```rust
/// Multiply-add, addend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmla[_u16]_z)
#[target_feature(enable = "sve")]
pub fn svmla_u16_z(
    pg: svbool_t,
    op1: svuint16_t,
    op2: svuint16_t,
    op3: svuint16_t,
) -> svuint16_t;

/// Multiply-add, addend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmla[_n_u16]_z)
#[target_feature(enable = "sve")]
pub fn svmla_n_u16_z(
    pg: svbool_t,
    op1: svuint16_t,
    op2: svuint16_t,
    op3: u16,
) -> svuint16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L26524).
