# SVE: replacing a vector in a tuple of two with `svset2`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svset2`

```rust
/// Change one vector in a tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svset2[_f32])
#[target_feature(enable = "sve")]
pub fn svset2_f32<const IMM_INDEX: i32>(
    tuple: svfloat32x2_t,
    x: svfloat32_t,
) -> svfloat32x2_t;

/// Change one vector in a tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svset2[_f64])
#[target_feature(enable = "sve")]
pub fn svset2_f64<const IMM_INDEX: i32>(
    tuple: svfloat64x2_t,
    x: svfloat64_t,
) -> svfloat64x2_t;

/// Change one vector in a tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svset2[_s8])
#[target_feature(enable = "sve")]
pub fn svset2_s8<const IMM_INDEX: i32>(tuple: svint8x2_t, x: svint8_t) -> svint8x2_t;

/// Change one vector in a tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svset2[_s16])
#[target_feature(enable = "sve")]
pub fn svset2_s16<const IMM_INDEX: i32>(tuple: svint16x2_t, x: svint16_t) -> svint16x2_t;

/// Change one vector in a tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svset2[_s32])
#[target_feature(enable = "sve")]
pub fn svset2_s32<const IMM_INDEX: i32>(tuple: svint32x2_t, x: svint32_t) -> svint32x2_t;

/// Change one vector in a tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svset2[_s64])
#[target_feature(enable = "sve")]
pub fn svset2_s64<const IMM_INDEX: i32>(tuple: svint64x2_t, x: svint64_t) -> svint64x2_t;

/// Change one vector in a tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svset2[_u8])
#[target_feature(enable = "sve")]
pub fn svset2_u8<const IMM_INDEX: i32>(tuple: svuint8x2_t, x: svuint8_t) -> svuint8x2_t;
```

```rust
/// Change one vector in a tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svset2[_u16])
#[target_feature(enable = "sve")]
pub fn svset2_u16<const IMM_INDEX: i32>(
    tuple: svuint16x2_t,
    x: svuint16_t,
) -> svuint16x2_t;

/// Change one vector in a tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svset2[_u32])
#[target_feature(enable = "sve")]
pub fn svset2_u32<const IMM_INDEX: i32>(
    tuple: svuint32x2_t,
    x: svuint32_t,
) -> svuint32x2_t;

/// Change one vector in a tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svset2[_u64])
#[target_feature(enable = "sve")]
pub fn svset2_u64<const IMM_INDEX: i32>(
    tuple: svuint64x2_t,
    x: svuint64_t,
) -> svuint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L36460).
