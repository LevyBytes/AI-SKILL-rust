# SVE: table lookup in one vector with `svtbl`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svtbl`

```rust
/// Table lookup in single-vector table
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtbl[_f32])
#[target_feature(enable = "sve")]
pub fn svtbl_f32(data: svfloat32_t, indices: svuint32_t) -> svfloat32_t;

/// Table lookup in single-vector table
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtbl[_f64])
#[target_feature(enable = "sve")]
pub fn svtbl_f64(data: svfloat64_t, indices: svuint64_t) -> svfloat64_t;

/// Table lookup in single-vector table
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtbl[_s8])
#[target_feature(enable = "sve")]
pub fn svtbl_s8(data: svint8_t, indices: svuint8_t) -> svint8_t;

/// Table lookup in single-vector table
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtbl[_s16])
#[target_feature(enable = "sve")]
pub fn svtbl_s16(data: svint16_t, indices: svuint16_t) -> svint16_t;

/// Table lookup in single-vector table
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtbl[_s32])
#[target_feature(enable = "sve")]
pub fn svtbl_s32(data: svint32_t, indices: svuint32_t) -> svint32_t;

/// Table lookup in single-vector table
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtbl[_s64])
#[target_feature(enable = "sve")]
pub fn svtbl_s64(data: svint64_t, indices: svuint64_t) -> svint64_t;

/// Table lookup in single-vector table
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtbl[_u8])
#[target_feature(enable = "sve")]
pub fn svtbl_u8(data: svuint8_t, indices: svuint8_t) -> svuint8_t;

/// Table lookup in single-vector table
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtbl[_u16])
#[target_feature(enable = "sve")]
pub fn svtbl_u16(data: svuint16_t, indices: svuint16_t) -> svuint16_t;
```

```rust
/// Table lookup in single-vector table
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtbl[_u32])
#[target_feature(enable = "sve")]
pub fn svtbl_u32(data: svuint32_t, indices: svuint32_t) -> svuint32_t;

/// Table lookup in single-vector table
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svtbl[_u64])
#[target_feature(enable = "sve")]
pub fn svtbl_u64(data: svuint64_t, indices: svuint64_t) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L42071).
