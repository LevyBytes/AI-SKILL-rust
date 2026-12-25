# SVE: a tuple of two vectors with `svcreate2`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svcreate2`

```rust
/// Create a tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcreate2[_f32])
#[target_feature(enable = "sve")]
pub fn svcreate2_f32(x0: svfloat32_t, x1: svfloat32_t) -> svfloat32x2_t;

/// Create a tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcreate2[_f64])
#[target_feature(enable = "sve")]
pub fn svcreate2_f64(x0: svfloat64_t, x1: svfloat64_t) -> svfloat64x2_t;

/// Create a tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcreate2[_s8])
#[target_feature(enable = "sve")]
pub fn svcreate2_s8(x0: svint8_t, x1: svint8_t) -> svint8x2_t;

/// Create a tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcreate2[_s16])
#[target_feature(enable = "sve")]
pub fn svcreate2_s16(x0: svint16_t, x1: svint16_t) -> svint16x2_t;

/// Create a tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcreate2[_s32])
#[target_feature(enable = "sve")]
pub fn svcreate2_s32(x0: svint32_t, x1: svint32_t) -> svint32x2_t;

/// Create a tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcreate2[_s64])
#[target_feature(enable = "sve")]
pub fn svcreate2_s64(x0: svint64_t, x1: svint64_t) -> svint64x2_t;

/// Create a tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcreate2[_u8])
#[target_feature(enable = "sve")]
pub fn svcreate2_u8(x0: svuint8_t, x1: svuint8_t) -> svuint8x2_t;

/// Create a tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcreate2[_u16])
#[target_feature(enable = "sve")]
pub fn svcreate2_u16(x0: svuint16_t, x1: svuint16_t) -> svuint16x2_t;
```

```rust
/// Create a tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcreate2[_u32])
#[target_feature(enable = "sve")]
pub fn svcreate2_u32(x0: svuint32_t, x1: svuint32_t) -> svuint32x2_t;

/// Create a tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcreate2[_u64])
#[target_feature(enable = "sve")]
pub fn svcreate2_u64(x0: svuint64_t, x1: svuint64_t) -> svuint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L7331).
