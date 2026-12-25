# SVE: reversing words within elements with `svrevw`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svrevw`

```rust
/// Reverse words within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevw[_s64]_m)
#[target_feature(enable = "sve")]
pub fn svrevw_s64_m(inactive: svint64_t, pg: svbool_t, op: svint64_t) -> svint64_t;

/// Reverse words within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevw[_s64]_x)
#[target_feature(enable = "sve")]
pub fn svrevw_s64_x(pg: svbool_t, op: svint64_t) -> svint64_t;

/// Reverse words within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevw[_s64]_z)
#[target_feature(enable = "sve")]
pub fn svrevw_s64_z(pg: svbool_t, op: svint64_t) -> svint64_t;

/// Reverse words within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevw[_u64]_m)
#[target_feature(enable = "sve")]
pub fn svrevw_u64_m(inactive: svuint64_t, pg: svbool_t, op: svuint64_t) -> svuint64_t;

/// Reverse words within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevw[_u64]_x)
#[target_feature(enable = "sve")]
pub fn svrevw_u64_x(pg: svbool_t, op: svuint64_t) -> svuint64_t;

/// Reverse words within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevw[_u64]_z)
#[target_feature(enable = "sve")]
pub fn svrevw_u64_z(pg: svbool_t, op: svuint64_t) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L35690).
