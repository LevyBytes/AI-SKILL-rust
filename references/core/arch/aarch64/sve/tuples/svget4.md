# SVE: reading a tuple of four vectors with `svget4`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svget4`

```rust
/// Extract one vector from a tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svget4[_f32])
#[target_feature(enable = "sve")]
pub fn svget4_f32<const IMM_INDEX: i32>(tuple: svfloat32x4_t) -> svfloat32_t;

/// Extract one vector from a tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svget4[_f64])
#[target_feature(enable = "sve")]
pub fn svget4_f64<const IMM_INDEX: i32>(tuple: svfloat64x4_t) -> svfloat64_t;

/// Extract one vector from a tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svget4[_s8])
#[target_feature(enable = "sve")]
pub fn svget4_s8<const IMM_INDEX: i32>(tuple: svint8x4_t) -> svint8_t;

/// Extract one vector from a tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svget4[_s16])
#[target_feature(enable = "sve")]
pub fn svget4_s16<const IMM_INDEX: i32>(tuple: svint16x4_t) -> svint16_t;

/// Extract one vector from a tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svget4[_s32])
#[target_feature(enable = "sve")]
pub fn svget4_s32<const IMM_INDEX: i32>(tuple: svint32x4_t) -> svint32_t;

/// Extract one vector from a tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svget4[_s64])
#[target_feature(enable = "sve")]
pub fn svget4_s64<const IMM_INDEX: i32>(tuple: svint64x4_t) -> svint64_t;

/// Extract one vector from a tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svget4[_u8])
#[target_feature(enable = "sve")]
pub fn svget4_u8<const IMM_INDEX: i32>(tuple: svuint8x4_t) -> svuint8_t;

/// Extract one vector from a tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svget4[_u16])
#[target_feature(enable = "sve")]
pub fn svget4_u16<const IMM_INDEX: i32>(tuple: svuint16x4_t) -> svuint16_t;
```

```rust
/// Extract one vector from a tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svget4[_u32])
#[target_feature(enable = "sve")]
pub fn svget4_u32<const IMM_INDEX: i32>(tuple: svuint32x4_t) -> svuint32_t;

/// Extract one vector from a tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svget4[_u64])
#[target_feature(enable = "sve")]
pub fn svget4_u64<const IMM_INDEX: i32>(tuple: svuint64x4_t) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L11322).
