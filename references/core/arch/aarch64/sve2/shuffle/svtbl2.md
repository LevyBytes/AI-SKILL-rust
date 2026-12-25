# SVE2: table lookup in two vectors with `svtbl2`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svtbl2`

```rust
/// Table lookup in two-vector table
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtbl2[_f32])
#[target_feature(enable = "sve,sve2")]
pub fn svtbl2_f32(data: svfloat32x2_t, indices: svuint32_t) -> svfloat32_t;

/// Table lookup in two-vector table
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtbl2[_f64])
#[target_feature(enable = "sve,sve2")]
pub fn svtbl2_f64(data: svfloat64x2_t, indices: svuint64_t) -> svfloat64_t;

/// Table lookup in two-vector table
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtbl2[_s8])
#[target_feature(enable = "sve,sve2")]
pub fn svtbl2_s8(data: svint8x2_t, indices: svuint8_t) -> svint8_t;

/// Table lookup in two-vector table
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtbl2[_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svtbl2_s16(data: svint16x2_t, indices: svuint16_t) -> svint16_t;

/// Table lookup in two-vector table
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtbl2[_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svtbl2_s32(data: svint32x2_t, indices: svuint32_t) -> svint32_t;

/// Table lookup in two-vector table
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtbl2[_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svtbl2_s64(data: svint64x2_t, indices: svuint64_t) -> svint64_t;

/// Table lookup in two-vector table
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtbl2[_u8])
#[target_feature(enable = "sve,sve2")]
pub fn svtbl2_u8(data: svuint8x2_t, indices: svuint8_t) -> svuint8_t;

/// Table lookup in two-vector table
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtbl2[_u16])
#[target_feature(enable = "sve,sve2")]
pub fn svtbl2_u16(data: svuint16x2_t, indices: svuint16_t) -> svuint16_t;
```

```rust
/// Table lookup in two-vector table
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtbl2[_u32])
#[target_feature(enable = "sve,sve2")]
pub fn svtbl2_u32(data: svuint32x2_t, indices: svuint32_t) -> svuint32_t;

/// Table lookup in two-vector table
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtbl2[_u64])
#[target_feature(enable = "sve,sve2")]
pub fn svtbl2_u64(data: svuint64x2_t, indices: svuint64_t) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L22196).
