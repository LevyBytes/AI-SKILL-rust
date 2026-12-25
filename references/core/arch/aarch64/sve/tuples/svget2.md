# SVE: reading a tuple of two vectors with `svget2`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svget2`

```rust
/// Extract one vector from a tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svget2[_f32])
#[target_feature(enable = "sve")]
pub fn svget2_f32<const IMM_INDEX: i32>(tuple: svfloat32x2_t) -> svfloat32_t;

/// Extract one vector from a tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svget2[_f64])
#[target_feature(enable = "sve")]
pub fn svget2_f64<const IMM_INDEX: i32>(tuple: svfloat64x2_t) -> svfloat64_t;

/// Extract one vector from a tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svget2[_s8])
#[target_feature(enable = "sve")]
pub fn svget2_s8<const IMM_INDEX: i32>(tuple: svint8x2_t) -> svint8_t;

/// Extract one vector from a tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svget2[_s16])
#[target_feature(enable = "sve")]
pub fn svget2_s16<const IMM_INDEX: i32>(tuple: svint16x2_t) -> svint16_t;

/// Extract one vector from a tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svget2[_s32])
#[target_feature(enable = "sve")]
pub fn svget2_s32<const IMM_INDEX: i32>(tuple: svint32x2_t) -> svint32_t;

/// Extract one vector from a tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svget2[_s64])
#[target_feature(enable = "sve")]
pub fn svget2_s64<const IMM_INDEX: i32>(tuple: svint64x2_t) -> svint64_t;

/// Extract one vector from a tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svget2[_u8])
#[target_feature(enable = "sve")]
pub fn svget2_u8<const IMM_INDEX: i32>(tuple: svuint8x2_t) -> svuint8_t;

/// Extract one vector from a tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svget2[_u16])
#[target_feature(enable = "sve")]
pub fn svget2_u16<const IMM_INDEX: i32>(tuple: svuint16x2_t) -> svuint16_t;
```

```rust
/// Extract one vector from a tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svget2[_u32])
#[target_feature(enable = "sve")]
pub fn svget2_u32<const IMM_INDEX: i32>(tuple: svuint32x2_t) -> svuint32_t;

/// Extract one vector from a tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svget2[_u64])
#[target_feature(enable = "sve")]
pub fn svget2_u64<const IMM_INDEX: i32>(tuple: svuint64x2_t) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L11142).
