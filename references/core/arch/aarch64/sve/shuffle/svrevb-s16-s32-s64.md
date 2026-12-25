# SVE: reversing bytes with `svrevb` on `s16` to `s64`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svrevb`

```rust
/// Reverse bytes within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevb[_s16]_m)
#[target_feature(enable = "sve")]
pub fn svrevb_s16_m(inactive: svint16_t, pg: svbool_t, op: svint16_t) -> svint16_t;

/// Reverse bytes within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevb[_s16]_x)
#[target_feature(enable = "sve")]
pub fn svrevb_s16_x(pg: svbool_t, op: svint16_t) -> svint16_t;

/// Reverse bytes within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevb[_s16]_z)
#[target_feature(enable = "sve")]
pub fn svrevb_s16_z(pg: svbool_t, op: svint16_t) -> svint16_t;

/// Reverse bytes within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevb[_s32]_m)
#[target_feature(enable = "sve")]
pub fn svrevb_s32_m(inactive: svint32_t, pg: svbool_t, op: svint32_t) -> svint32_t;

/// Reverse bytes within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevb[_s32]_x)
#[target_feature(enable = "sve")]
pub fn svrevb_s32_x(pg: svbool_t, op: svint32_t) -> svint32_t;

/// Reverse bytes within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevb[_s32]_z)
#[target_feature(enable = "sve")]
pub fn svrevb_s32_z(pg: svbool_t, op: svint32_t) -> svint32_t;

/// Reverse bytes within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevb[_s64]_m)
#[target_feature(enable = "sve")]
pub fn svrevb_s64_m(inactive: svint64_t, pg: svbool_t, op: svint64_t) -> svint64_t;

/// Reverse bytes within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevb[_s64]_x)
#[target_feature(enable = "sve")]
pub fn svrevb_s64_x(pg: svbool_t, op: svint64_t) -> svint64_t;
```

```rust
/// Reverse bytes within elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrevb[_s64]_z)
#[target_feature(enable = "sve")]
pub fn svrevb_s64_z(pg: svbool_t, op: svint64_t) -> svint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L35400).
