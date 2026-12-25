# SVE: logical inversion with `svcnot` on `s8` to `s64`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svcnot`

```rust
/// Logically invert boolean condition
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnot[_s8]_m)
#[target_feature(enable = "sve")]
pub fn svcnot_s8_m(inactive: svint8_t, pg: svbool_t, op: svint8_t) -> svint8_t;

/// Logically invert boolean condition
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnot[_s8]_x)
#[target_feature(enable = "sve")]
pub fn svcnot_s8_x(pg: svbool_t, op: svint8_t) -> svint8_t;

/// Logically invert boolean condition
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnot[_s8]_z)
#[target_feature(enable = "sve")]
pub fn svcnot_s8_z(pg: svbool_t, op: svint8_t) -> svint8_t;

/// Logically invert boolean condition
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnot[_s16]_m)
#[target_feature(enable = "sve")]
pub fn svcnot_s16_m(inactive: svint16_t, pg: svbool_t, op: svint16_t) -> svint16_t;

/// Logically invert boolean condition
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnot[_s16]_x)
#[target_feature(enable = "sve")]
pub fn svcnot_s16_x(pg: svbool_t, op: svint16_t) -> svint16_t;

/// Logically invert boolean condition
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnot[_s16]_z)
#[target_feature(enable = "sve")]
pub fn svcnot_s16_z(pg: svbool_t, op: svint16_t) -> svint16_t;

/// Logically invert boolean condition
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnot[_s32]_m)
#[target_feature(enable = "sve")]
pub fn svcnot_s32_m(inactive: svint32_t, pg: svbool_t, op: svint32_t) -> svint32_t;

/// Logically invert boolean condition
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnot[_s32]_x)
#[target_feature(enable = "sve")]
pub fn svcnot_s32_x(pg: svbool_t, op: svint32_t) -> svint32_t;
```

```rust
/// Logically invert boolean condition
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnot[_s32]_z)
#[target_feature(enable = "sve")]
pub fn svcnot_s32_z(pg: svbool_t, op: svint32_t) -> svint32_t;

/// Logically invert boolean condition
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnot[_s64]_m)
#[target_feature(enable = "sve")]
pub fn svcnot_s64_m(inactive: svint64_t, pg: svbool_t, op: svint64_t) -> svint64_t;

/// Logically invert boolean condition
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnot[_s64]_x)
#[target_feature(enable = "sve")]
pub fn svcnot_s64_x(pg: svbool_t, op: svint64_t) -> svint64_t;

/// Logically invert boolean condition
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnot[_s64]_z)
#[target_feature(enable = "sve")]
pub fn svcnot_s64_z(pg: svbool_t, op: svint64_t) -> svint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L6583).
