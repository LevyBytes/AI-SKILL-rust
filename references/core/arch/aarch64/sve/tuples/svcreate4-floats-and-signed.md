# SVE: a tuple of four vectors with `svcreate4` on `f32`, `f64` and `s8` to `s64`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svcreate4`

```rust
/// Create a tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcreate4[_f32])
#[target_feature(enable = "sve")]
pub fn svcreate4_f32(
    x0: svfloat32_t,
    x1: svfloat32_t,
    x2: svfloat32_t,
    x3: svfloat32_t,
) -> svfloat32x4_t;

/// Create a tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcreate4[_f64])
#[target_feature(enable = "sve")]
pub fn svcreate4_f64(
    x0: svfloat64_t,
    x1: svfloat64_t,
    x2: svfloat64_t,
    x3: svfloat64_t,
) -> svfloat64x4_t;

/// Create a tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcreate4[_s8])
#[target_feature(enable = "sve")]
pub fn svcreate4_s8(x0: svint8_t, x1: svint8_t, x2: svint8_t, x3: svint8_t) -> svint8x4_t;

/// Create a tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcreate4[_s16])
#[target_feature(enable = "sve")]
pub fn svcreate4_s16(
    x0: svint16_t,
    x1: svint16_t,
    x2: svint16_t,
    x3: svint16_t,
) -> svint16x4_t;
```

```rust
/// Create a tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcreate4[_s32])
#[target_feature(enable = "sve")]
pub fn svcreate4_s32(
    x0: svint32_t,
    x1: svint32_t,
    x2: svint32_t,
    x3: svint32_t,
) -> svint32x4_t;

/// Create a tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcreate4[_s64])
#[target_feature(enable = "sve")]
pub fn svcreate4_s64(
    x0: svint64_t,
    x1: svint64_t,
    x2: svint64_t,
    x3: svint64_t,
) -> svint64x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L7491).
