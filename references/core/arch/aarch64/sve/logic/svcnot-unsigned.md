# SVE: logical inversion with `svcnot` on `u8` to `u64`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svcnot`

```rust
/// Logically invert boolean condition
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnot[_u8]_m)
#[target_feature(enable = "sve")]
pub fn svcnot_u8_m(inactive: svuint8_t, pg: svbool_t, op: svuint8_t) -> svuint8_t;

/// Logically invert boolean condition
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnot[_u8]_x)
#[target_feature(enable = "sve")]
pub fn svcnot_u8_x(pg: svbool_t, op: svuint8_t) -> svuint8_t;

/// Logically invert boolean condition
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnot[_u8]_z)
#[target_feature(enable = "sve")]
pub fn svcnot_u8_z(pg: svbool_t, op: svuint8_t) -> svuint8_t;

/// Logically invert boolean condition
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnot[_u16]_m)
#[target_feature(enable = "sve")]
pub fn svcnot_u16_m(inactive: svuint16_t, pg: svbool_t, op: svuint16_t) -> svuint16_t;

/// Logically invert boolean condition
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnot[_u16]_x)
#[target_feature(enable = "sve")]
pub fn svcnot_u16_x(pg: svbool_t, op: svuint16_t) -> svuint16_t;

/// Logically invert boolean condition
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnot[_u16]_z)
#[target_feature(enable = "sve")]
pub fn svcnot_u16_z(pg: svbool_t, op: svuint16_t) -> svuint16_t;

/// Logically invert boolean condition
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnot[_u32]_m)
#[target_feature(enable = "sve")]
pub fn svcnot_u32_m(inactive: svuint32_t, pg: svbool_t, op: svuint32_t) -> svuint32_t;

/// Logically invert boolean condition
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnot[_u32]_x)
#[target_feature(enable = "sve")]
pub fn svcnot_u32_x(pg: svbool_t, op: svuint32_t) -> svuint32_t;
```

```rust
/// Logically invert boolean condition
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnot[_u32]_z)
#[target_feature(enable = "sve")]
pub fn svcnot_u32_z(pg: svbool_t, op: svuint32_t) -> svuint32_t;

/// Logically invert boolean condition
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnot[_u64]_m)
#[target_feature(enable = "sve")]
pub fn svcnot_u64_m(inactive: svuint64_t, pg: svbool_t, op: svuint64_t) -> svuint64_t;

/// Logically invert boolean condition
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnot[_u64]_x)
#[target_feature(enable = "sve")]
pub fn svcnot_u64_x(pg: svbool_t, op: svuint64_t) -> svuint64_t;

/// Logically invert boolean condition
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnot[_u64]_z)
#[target_feature(enable = "sve")]
pub fn svcnot_u64_z(pg: svbool_t, op: svuint64_t) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L6707).
