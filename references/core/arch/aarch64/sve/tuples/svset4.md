# SVE: replacing a vector in a tuple of four with `svset4`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svset4`

```rust
/// Change one vector in a tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svset4[_f32])
#[target_feature(enable = "sve")]
pub fn svset4_f32<const IMM_INDEX: i32>(
    tuple: svfloat32x4_t,
    x: svfloat32_t,
) -> svfloat32x4_t;

/// Change one vector in a tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svset4[_f64])
#[target_feature(enable = "sve")]
pub fn svset4_f64<const IMM_INDEX: i32>(
    tuple: svfloat64x4_t,
    x: svfloat64_t,
) -> svfloat64x4_t;

/// Change one vector in a tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svset4[_s8])
#[target_feature(enable = "sve")]
pub fn svset4_s8<const IMM_INDEX: i32>(tuple: svint8x4_t, x: svint8_t) -> svint8x4_t;

/// Change one vector in a tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svset4[_s16])
#[target_feature(enable = "sve")]
pub fn svset4_s16<const IMM_INDEX: i32>(tuple: svint16x4_t, x: svint16_t) -> svint16x4_t;

/// Change one vector in a tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svset4[_s32])
#[target_feature(enable = "sve")]
pub fn svset4_s32<const IMM_INDEX: i32>(tuple: svint32x4_t, x: svint32_t) -> svint32x4_t;

/// Change one vector in a tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svset4[_s64])
#[target_feature(enable = "sve")]
pub fn svset4_s64<const IMM_INDEX: i32>(tuple: svint64x4_t, x: svint64_t) -> svint64x4_t;

/// Change one vector in a tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svset4[_u8])
#[target_feature(enable = "sve")]
pub fn svset4_u8<const IMM_INDEX: i32>(tuple: svuint8x4_t, x: svuint8_t) -> svuint8x4_t;
```

```rust
/// Change one vector in a tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svset4[_u16])
#[target_feature(enable = "sve")]
pub fn svset4_u16<const IMM_INDEX: i32>(
    tuple: svuint16x4_t,
    x: svuint16_t,
) -> svuint16x4_t;

/// Change one vector in a tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svset4[_u32])
#[target_feature(enable = "sve")]
pub fn svset4_u32<const IMM_INDEX: i32>(
    tuple: svuint32x4_t,
    x: svuint32_t,
) -> svuint32x4_t;

/// Change one vector in a tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svset4[_u64])
#[target_feature(enable = "sve")]
pub fn svset4_u64<const IMM_INDEX: i32>(
    tuple: svuint64x4_t,
    x: svuint64_t,
) -> svuint64x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L36640).
