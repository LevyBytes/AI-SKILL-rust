# SVE: splicing two vectors with `svsplice`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svsplice`

```rust
/// Splice two vectors under predicate control
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsplice[_f32])
#[target_feature(enable = "sve")]
pub fn svsplice_f32(pg: svbool_t, op1: svfloat32_t, op2: svfloat32_t) -> svfloat32_t;

/// Splice two vectors under predicate control
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsplice[_f64])
#[target_feature(enable = "sve")]
pub fn svsplice_f64(pg: svbool_t, op1: svfloat64_t, op2: svfloat64_t) -> svfloat64_t;

/// Splice two vectors under predicate control
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsplice[_s8])
#[target_feature(enable = "sve")]
pub fn svsplice_s8(pg: svbool_t, op1: svint8_t, op2: svint8_t) -> svint8_t;

/// Splice two vectors under predicate control
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsplice[_s16])
#[target_feature(enable = "sve")]
pub fn svsplice_s16(pg: svbool_t, op1: svint16_t, op2: svint16_t) -> svint16_t;

/// Splice two vectors under predicate control
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsplice[_s32])
#[target_feature(enable = "sve")]
pub fn svsplice_s32(pg: svbool_t, op1: svint32_t, op2: svint32_t) -> svint32_t;

/// Splice two vectors under predicate control
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsplice[_s64])
#[target_feature(enable = "sve")]
pub fn svsplice_s64(pg: svbool_t, op1: svint64_t, op2: svint64_t) -> svint64_t;

/// Splice two vectors under predicate control
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsplice[_u8])
#[target_feature(enable = "sve")]
pub fn svsplice_u8(pg: svbool_t, op1: svuint8_t, op2: svuint8_t) -> svuint8_t;

/// Splice two vectors under predicate control
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsplice[_u16])
#[target_feature(enable = "sve")]
pub fn svsplice_u16(pg: svbool_t, op1: svuint16_t, op2: svuint16_t) -> svuint16_t;
```

```rust
/// Splice two vectors under predicate control
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsplice[_u32])
#[target_feature(enable = "sve")]
pub fn svsplice_u32(pg: svbool_t, op1: svuint32_t, op2: svuint32_t) -> svuint32_t;

/// Splice two vectors under predicate control
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsplice[_u64])
#[target_feature(enable = "sve")]
pub fn svsplice_u64(pg: svbool_t, op1: svuint64_t, op2: svuint64_t) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L36744).
