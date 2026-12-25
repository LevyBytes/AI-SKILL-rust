# SVE: multiply-subtract, multiplicand first, with `svmsb` on `u16`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svmsb`

```rust
/// Multiply-subtract, multiplicand first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmsb[_u16]_m)
#[target_feature(enable = "sve")]
pub fn svmsb_u16_m(
    pg: svbool_t,
    op1: svuint16_t,
    op2: svuint16_t,
    op3: svuint16_t,
) -> svuint16_t;

/// Multiply-subtract, multiplicand first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmsb[_n_u16]_m)
#[target_feature(enable = "sve")]
pub fn svmsb_n_u16_m(
    pg: svbool_t,
    op1: svuint16_t,
    op2: svuint16_t,
    op3: u16,
) -> svuint16_t;

/// Multiply-subtract, multiplicand first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmsb[_u16]_x)
#[target_feature(enable = "sve")]
pub fn svmsb_u16_x(
    pg: svbool_t,
    op1: svuint16_t,
    op2: svuint16_t,
    op3: svuint16_t,
) -> svuint16_t;

/// Multiply-subtract, multiplicand first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmsb[_n_u16]_x)
#[target_feature(enable = "sve")]
pub fn svmsb_n_u16_x(
    pg: svbool_t,
    op1: svuint16_t,
    op2: svuint16_t,
    op3: u16,
) -> svuint16_t;
```

```rust
/// Multiply-subtract, multiplicand first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmsb[_u16]_z)
#[target_feature(enable = "sve")]
pub fn svmsb_u16_z(
    pg: svbool_t,
    op1: svuint16_t,
    op2: svuint16_t,
    op3: svuint16_t,
) -> svuint16_t;

/// Multiply-subtract, multiplicand first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmsb[_n_u16]_z)
#[target_feature(enable = "sve")]
pub fn svmsb_n_u16_z(
    pg: svbool_t,
    op1: svuint16_t,
    op2: svuint16_t,
    op3: u16,
) -> svuint16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L27909).
