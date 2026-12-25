# SVE: replacing a vector in a tuple of three with `svset3`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svset3`

```rust
/// Change one vector in a tuple of three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svset3[_f32])
#[target_feature(enable = "sve")]
pub fn svset3_f32<const IMM_INDEX: i32>(
    tuple: svfloat32x3_t,
    x: svfloat32_t,
) -> svfloat32x3_t;

/// Change one vector in a tuple of three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svset3[_f64])
#[target_feature(enable = "sve")]
pub fn svset3_f64<const IMM_INDEX: i32>(
    tuple: svfloat64x3_t,
    x: svfloat64_t,
) -> svfloat64x3_t;

/// Change one vector in a tuple of three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svset3[_s8])
#[target_feature(enable = "sve")]
pub fn svset3_s8<const IMM_INDEX: i32>(tuple: svint8x3_t, x: svint8_t) -> svint8x3_t;

/// Change one vector in a tuple of three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svset3[_s16])
#[target_feature(enable = "sve")]
pub fn svset3_s16<const IMM_INDEX: i32>(tuple: svint16x3_t, x: svint16_t) -> svint16x3_t;

/// Change one vector in a tuple of three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svset3[_s32])
#[target_feature(enable = "sve")]
pub fn svset3_s32<const IMM_INDEX: i32>(tuple: svint32x3_t, x: svint32_t) -> svint32x3_t;

/// Change one vector in a tuple of three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svset3[_s64])
#[target_feature(enable = "sve")]
pub fn svset3_s64<const IMM_INDEX: i32>(tuple: svint64x3_t, x: svint64_t) -> svint64x3_t;

/// Change one vector in a tuple of three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svset3[_u8])
#[target_feature(enable = "sve")]
pub fn svset3_u8<const IMM_INDEX: i32>(tuple: svuint8x3_t, x: svuint8_t) -> svuint8x3_t;
```

```rust
/// Change one vector in a tuple of three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svset3[_u16])
#[target_feature(enable = "sve")]
pub fn svset3_u16<const IMM_INDEX: i32>(
    tuple: svuint16x3_t,
    x: svuint16_t,
) -> svuint16x3_t;

/// Change one vector in a tuple of three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svset3[_u32])
#[target_feature(enable = "sve")]
pub fn svset3_u32<const IMM_INDEX: i32>(
    tuple: svuint32x3_t,
    x: svuint32_t,
) -> svuint32x3_t;

/// Change one vector in a tuple of three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svset3[_u64])
#[target_feature(enable = "sve")]
pub fn svset3_u64<const IMM_INDEX: i32>(
    tuple: svuint64x3_t,
    x: svuint64_t,
) -> svuint64x3_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L36550).
