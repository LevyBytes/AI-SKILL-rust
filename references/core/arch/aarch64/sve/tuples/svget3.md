# SVE: reading a tuple of three vectors with `svget3`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svget3`

```rust
/// Extract one vector from a tuple of three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svget3[_f32])
#[target_feature(enable = "sve")]
pub fn svget3_f32<const IMM_INDEX: i32>(tuple: svfloat32x3_t) -> svfloat32_t;

/// Extract one vector from a tuple of three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svget3[_f64])
#[target_feature(enable = "sve")]
pub fn svget3_f64<const IMM_INDEX: i32>(tuple: svfloat64x3_t) -> svfloat64_t;

/// Extract one vector from a tuple of three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svget3[_s8])
#[target_feature(enable = "sve")]
pub fn svget3_s8<const IMM_INDEX: i32>(tuple: svint8x3_t) -> svint8_t;

/// Extract one vector from a tuple of three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svget3[_s16])
#[target_feature(enable = "sve")]
pub fn svget3_s16<const IMM_INDEX: i32>(tuple: svint16x3_t) -> svint16_t;

/// Extract one vector from a tuple of three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svget3[_s32])
#[target_feature(enable = "sve")]
pub fn svget3_s32<const IMM_INDEX: i32>(tuple: svint32x3_t) -> svint32_t;

/// Extract one vector from a tuple of three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svget3[_s64])
#[target_feature(enable = "sve")]
pub fn svget3_s64<const IMM_INDEX: i32>(tuple: svint64x3_t) -> svint64_t;

/// Extract one vector from a tuple of three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svget3[_u8])
#[target_feature(enable = "sve")]
pub fn svget3_u8<const IMM_INDEX: i32>(tuple: svuint8x3_t) -> svuint8_t;

/// Extract one vector from a tuple of three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svget3[_u16])
#[target_feature(enable = "sve")]
pub fn svget3_u16<const IMM_INDEX: i32>(tuple: svuint16x3_t) -> svuint16_t;
```

```rust
/// Extract one vector from a tuple of three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svget3[_u32])
#[target_feature(enable = "sve")]
pub fn svget3_u32<const IMM_INDEX: i32>(tuple: svuint32x3_t) -> svuint32_t;

/// Extract one vector from a tuple of three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svget3[_u64])
#[target_feature(enable = "sve")]
pub fn svget3_u64<const IMM_INDEX: i32>(tuple: svuint64x3_t) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L11232).
