# SVE: multiply-add, addend first, with `svmla` on `u8`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svmla`

```rust
/// Multiply-add, addend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmla[_u8]_m)
#[target_feature(enable = "sve")]
pub fn svmla_u8_m(
    pg: svbool_t,
    op1: svuint8_t,
    op2: svuint8_t,
    op3: svuint8_t,
) -> svuint8_t;

/// Multiply-add, addend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmla[_n_u8]_m)
#[target_feature(enable = "sve")]
pub fn svmla_n_u8_m(pg: svbool_t, op1: svuint8_t, op2: svuint8_t, op3: u8) -> svuint8_t;

/// Multiply-add, addend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmla[_u8]_x)
#[target_feature(enable = "sve")]
pub fn svmla_u8_x(
    pg: svbool_t,
    op1: svuint8_t,
    op2: svuint8_t,
    op3: svuint8_t,
) -> svuint8_t;

/// Multiply-add, addend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmla[_n_u8]_x)
#[target_feature(enable = "sve")]
pub fn svmla_n_u8_x(pg: svbool_t, op1: svuint8_t, op2: svuint8_t, op3: u8) -> svuint8_t;

/// Multiply-add, addend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmla[_u8]_z)
#[target_feature(enable = "sve")]
pub fn svmla_u8_z(
    pg: svbool_t,
    op1: svuint8_t,
    op2: svuint8_t,
    op3: svuint8_t,
) -> svuint8_t;
```

```rust
/// Multiply-add, addend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmla[_n_u8]_z)
#[target_feature(enable = "sve")]
pub fn svmla_n_u8_z(pg: svbool_t, op1: svuint8_t, op2: svuint8_t, op3: u8) -> svuint8_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L26470).
