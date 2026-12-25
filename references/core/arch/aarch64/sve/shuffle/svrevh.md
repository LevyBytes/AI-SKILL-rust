# SVE: reversing halfwords within elements with `svrevh`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svrevh`

```rust
/// Reverse halfwords within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevh[_s32]_m)
#[target_feature(enable = "sve")]
pub fn svrevh_s32_m(inactive: svint32_t, pg: svbool_t, op: svint32_t) -> svint32_t;

/// Reverse halfwords within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevh[_s32]_x)
#[target_feature(enable = "sve")]
pub fn svrevh_s32_x(pg: svbool_t, op: svint32_t) -> svint32_t;

/// Reverse halfwords within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevh[_s32]_z)
#[target_feature(enable = "sve")]
pub fn svrevh_s32_z(pg: svbool_t, op: svint32_t) -> svint32_t;

/// Reverse halfwords within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevh[_s64]_m)
#[target_feature(enable = "sve")]
pub fn svrevh_s64_m(inactive: svint64_t, pg: svbool_t, op: svint64_t) -> svint64_t;

/// Reverse halfwords within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevh[_s64]_x)
#[target_feature(enable = "sve")]
pub fn svrevh_s64_x(pg: svbool_t, op: svint64_t) -> svint64_t;

/// Reverse halfwords within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevh[_s64]_z)
#[target_feature(enable = "sve")]
pub fn svrevh_s64_z(pg: svbool_t, op: svint64_t) -> svint64_t;

/// Reverse halfwords within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevh[_u32]_m)
#[target_feature(enable = "sve")]
pub fn svrevh_u32_m(inactive: svuint32_t, pg: svbool_t, op: svuint32_t) -> svuint32_t;

/// Reverse halfwords within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevh[_u32]_x)
#[target_feature(enable = "sve")]
pub fn svrevh_u32_x(pg: svbool_t, op: svuint32_t) -> svuint32_t;
```

```rust
/// Reverse halfwords within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevh[_u32]_z)
#[target_feature(enable = "sve")]
pub fn svrevh_u32_z(pg: svbool_t, op: svuint32_t) -> svuint32_t;

/// Reverse halfwords within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevh[_u64]_m)
#[target_feature(enable = "sve")]
pub fn svrevh_u64_m(inactive: svuint64_t, pg: svbool_t, op: svuint64_t) -> svuint64_t;

/// Reverse halfwords within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevh[_u64]_x)
#[target_feature(enable = "sve")]
pub fn svrevh_u64_x(pg: svbool_t, op: svuint64_t) -> svuint64_t;

/// Reverse halfwords within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevh[_u64]_z)
#[target_feature(enable = "sve")]
pub fn svrevh_u64_z(pg: svbool_t, op: svuint64_t) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L35574).
