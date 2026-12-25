# SVE2: merging table lookup with `svtbx`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svtbx`

```rust
/// Table lookup in single-vector table (merging)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtbx[_f32])
#[target_feature(enable = "sve,sve2")]
pub fn svtbx_f32(
    fallback: svfloat32_t,
    data: svfloat32_t,
    indices: svuint32_t,
) -> svfloat32_t;

/// Table lookup in single-vector table (merging)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtbx[_f64])
#[target_feature(enable = "sve,sve2")]
pub fn svtbx_f64(
    fallback: svfloat64_t,
    data: svfloat64_t,
    indices: svuint64_t,
) -> svfloat64_t;

/// Table lookup in single-vector table (merging)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtbx[_s8])
#[target_feature(enable = "sve,sve2")]
pub fn svtbx_s8(fallback: svint8_t, data: svint8_t, indices: svuint8_t) -> svint8_t;

/// Table lookup in single-vector table (merging)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtbx[_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svtbx_s16(fallback: svint16_t, data: svint16_t, indices: svuint16_t) -> svint16_t;

/// Table lookup in single-vector table (merging)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtbx[_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svtbx_s32(fallback: svint32_t, data: svint32_t, indices: svuint32_t) -> svint32_t;

/// Table lookup in single-vector table (merging)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtbx[_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svtbx_s64(fallback: svint64_t, data: svint64_t, indices: svuint64_t) -> svint64_t;
```

```rust
/// Table lookup in single-vector table (merging)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtbx[_u8])
#[target_feature(enable = "sve,sve2")]
pub fn svtbx_u8(fallback: svuint8_t, data: svuint8_t, indices: svuint8_t) -> svuint8_t;

/// Table lookup in single-vector table (merging)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtbx[_u16])
#[target_feature(enable = "sve,sve2")]
pub fn svtbx_u16(
    fallback: svuint16_t,
    data: svuint16_t,
    indices: svuint16_t,
) -> svuint16_t;

/// Table lookup in single-vector table (merging)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtbx[_u32])
#[target_feature(enable = "sve,sve2")]
pub fn svtbx_u32(
    fallback: svuint32_t,
    data: svuint32_t,
    indices: svuint32_t,
) -> svuint32_t;

/// Table lookup in single-vector table (merging)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtbx[_u64])
#[target_feature(enable = "sve,sve2")]
pub fn svtbx_u64(
    fallback: svuint64_t,
    data: svuint64_t,
    indices: svuint64_t,
) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L22346).
