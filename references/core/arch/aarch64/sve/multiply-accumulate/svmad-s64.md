# SVE: multiply-add, multiplicand first, with `svmad` on `s64`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svmad`

```rust
/// Multiply-add, multiplicand first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmad[_s64]_m)
#[target_feature(enable = "sve")]
pub fn svmad_s64_m(
    pg: svbool_t,
    op1: svint64_t,
    op2: svint64_t,
    op3: svint64_t,
) -> svint64_t;

/// Multiply-add, multiplicand first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmad[_n_s64]_m)
#[target_feature(enable = "sve")]
pub fn svmad_n_s64_m(pg: svbool_t, op1: svint64_t, op2: svint64_t, op3: i64) -> svint64_t;

/// Multiply-add, multiplicand first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmad[_s64]_x)
#[target_feature(enable = "sve")]
pub fn svmad_s64_x(
    pg: svbool_t,
    op1: svint64_t,
    op2: svint64_t,
    op3: svint64_t,
) -> svint64_t;

/// Multiply-add, multiplicand first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmad[_n_s64]_x)
#[target_feature(enable = "sve")]
pub fn svmad_n_s64_x(pg: svbool_t, op1: svint64_t, op2: svint64_t, op3: i64) -> svint64_t;

/// Multiply-add, multiplicand first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmad[_s64]_z)
#[target_feature(enable = "sve")]
pub fn svmad_s64_z(
    pg: svbool_t,
    op1: svint64_t,
    op2: svint64_t,
    op3: svint64_t,
) -> svint64_t;
```

```rust
/// Multiply-add, multiplicand first
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmad[_n_s64]_z)
#[target_feature(enable = "sve")]
pub fn svmad_n_s64_z(pg: svbool_t, op1: svint64_t, op2: svint64_t, op3: i64) -> svint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L24088).
