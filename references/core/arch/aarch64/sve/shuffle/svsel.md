# SVE: choosing between two vectors with `svsel`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svsel`

```rust
/// Conditionally select elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsel[_f32])
#[target_feature(enable = "sve")]
pub fn svsel_f32(pg: svbool_t, op1: svfloat32_t, op2: svfloat32_t) -> svfloat32_t;

/// Conditionally select elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsel[_f64])
#[target_feature(enable = "sve")]
pub fn svsel_f64(pg: svbool_t, op1: svfloat64_t, op2: svfloat64_t) -> svfloat64_t;

/// Conditionally select elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsel[_s8])
#[target_feature(enable = "sve")]
pub fn svsel_s8(pg: svbool_t, op1: svint8_t, op2: svint8_t) -> svint8_t;

/// Conditionally select elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsel[_s16])
#[target_feature(enable = "sve")]
pub fn svsel_s16(pg: svbool_t, op1: svint16_t, op2: svint16_t) -> svint16_t;

/// Conditionally select elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsel[_s32])
#[target_feature(enable = "sve")]
pub fn svsel_s32(pg: svbool_t, op1: svint32_t, op2: svint32_t) -> svint32_t;

/// Conditionally select elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsel[_s64])
#[target_feature(enable = "sve")]
pub fn svsel_s64(pg: svbool_t, op1: svint64_t, op2: svint64_t) -> svint64_t;

/// Conditionally select elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsel[_u8])
#[target_feature(enable = "sve")]
pub fn svsel_u8(pg: svbool_t, op1: svuint8_t, op2: svuint8_t) -> svuint8_t;

/// Conditionally select elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsel[_u16])
#[target_feature(enable = "sve")]
pub fn svsel_u16(pg: svbool_t, op1: svuint16_t, op2: svuint16_t) -> svuint16_t;
```

```rust
/// Conditionally select elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsel[_u32])
#[target_feature(enable = "sve")]
pub fn svsel_u32(pg: svbool_t, op1: svuint32_t, op2: svuint32_t) -> svuint32_t;

/// Conditionally select elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsel[_u64])
#[target_feature(enable = "sve")]
pub fn svsel_u64(pg: svbool_t, op1: svuint64_t, op2: svuint64_t) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L36371).
