# SVE: multiply-subtract, minuend first, with `svmls` on `s32`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svmls`

```rust
/// Multiply-subtract, minuend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmls[_s32]_m)
#[target_feature(enable = "sve")]
pub fn svmls_s32_m(
    pg: svbool_t,
    op1: svint32_t,
    op2: svint32_t,
    op3: svint32_t,
) -> svint32_t;

/// Multiply-subtract, minuend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmls[_n_s32]_m)
#[target_feature(enable = "sve")]
pub fn svmls_n_s32_m(pg: svbool_t, op1: svint32_t, op2: svint32_t, op3: i32) -> svint32_t;

/// Multiply-subtract, minuend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmls[_s32]_x)
#[target_feature(enable = "sve")]
pub fn svmls_s32_x(
    pg: svbool_t,
    op1: svint32_t,
    op2: svint32_t,
    op3: svint32_t,
) -> svint32_t;

/// Multiply-subtract, minuend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmls[_n_s32]_x)
#[target_feature(enable = "sve")]
pub fn svmls_n_s32_x(pg: svbool_t, op1: svint32_t, op2: svint32_t, op3: i32) -> svint32_t;

/// Multiply-subtract, minuend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmls[_s32]_z)
#[target_feature(enable = "sve")]
pub fn svmls_s32_z(
    pg: svbool_t,
    op1: svint32_t,
    op2: svint32_t,
    op3: svint32_t,
) -> svint32_t;
```

```rust
/// Multiply-subtract, minuend first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmls[_n_s32]_z)
#[target_feature(enable = "sve")]
pub fn svmls_n_s32_z(pg: svbool_t, op1: svint32_t, op2: svint32_t, op3: i32) -> svint32_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L27011).
