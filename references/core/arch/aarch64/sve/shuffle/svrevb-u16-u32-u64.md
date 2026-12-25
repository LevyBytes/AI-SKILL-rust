# SVE: reversing bytes with `svrevb` on `u16` to `u64`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svrevb`

```rust
/// Reverse bytes within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevb[_u16]_m)
#[target_feature(enable = "sve")]
pub fn svrevb_u16_m(inactive: svuint16_t, pg: svbool_t, op: svuint16_t) -> svuint16_t;

/// Reverse bytes within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevb[_u16]_x)
#[target_feature(enable = "sve")]
pub fn svrevb_u16_x(pg: svbool_t, op: svuint16_t) -> svuint16_t;

/// Reverse bytes within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevb[_u16]_z)
#[target_feature(enable = "sve")]
pub fn svrevb_u16_z(pg: svbool_t, op: svuint16_t) -> svuint16_t;

/// Reverse bytes within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevb[_u32]_m)
#[target_feature(enable = "sve")]
pub fn svrevb_u32_m(inactive: svuint32_t, pg: svbool_t, op: svuint32_t) -> svuint32_t;

/// Reverse bytes within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevb[_u32]_x)
#[target_feature(enable = "sve")]
pub fn svrevb_u32_x(pg: svbool_t, op: svuint32_t) -> svuint32_t;

/// Reverse bytes within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevb[_u32]_z)
#[target_feature(enable = "sve")]
pub fn svrevb_u32_z(pg: svbool_t, op: svuint32_t) -> svuint32_t;

/// Reverse bytes within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevb[_u64]_m)
#[target_feature(enable = "sve")]
pub fn svrevb_u64_m(inactive: svuint64_t, pg: svbool_t, op: svuint64_t) -> svuint64_t;

/// Reverse bytes within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevb[_u64]_x)
#[target_feature(enable = "sve")]
pub fn svrevb_u64_x(pg: svbool_t, op: svuint64_t) -> svuint64_t;
```

```rust
/// Reverse bytes within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevb[_u64]_z)
#[target_feature(enable = "sve")]
pub fn svrevb_u64_z(pg: svbool_t, op: svuint64_t) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L35493).
