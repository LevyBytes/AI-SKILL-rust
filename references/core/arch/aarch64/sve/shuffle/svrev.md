# SVE: reversing all elements with `svrev`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svrev`

```rust
/// Reverse all elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrev_b16)
#[target_feature(enable = "sve")]
pub fn svrev_b16(op: svbool_t) -> svbool_t;

/// Reverse all elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrev_b32)
#[target_feature(enable = "sve")]
pub fn svrev_b32(op: svbool_t) -> svbool_t;

/// Reverse all elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrev_b64)
#[target_feature(enable = "sve")]
pub fn svrev_b64(op: svbool_t) -> svbool_t;

/// Reverse all elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrev[_f32])
#[target_feature(enable = "sve")]
pub fn svrev_f32(op: svfloat32_t) -> svfloat32_t;

/// Reverse all elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrev[_f64])
#[target_feature(enable = "sve")]
pub fn svrev_f64(op: svfloat64_t) -> svfloat64_t;

/// Reverse all elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrev[_s8])
#[target_feature(enable = "sve")]
pub fn svrev_s8(op: svint8_t) -> svint8_t;

/// Reverse all elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrev[_s16])
#[target_feature(enable = "sve")]
pub fn svrev_s16(op: svint16_t) -> svint16_t;

/// Reverse all elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrev[_s32])
#[target_feature(enable = "sve")]
pub fn svrev_s32(op: svint32_t) -> svint32_t;
```

```rust
/// Reverse all elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrev[_s64])
#[target_feature(enable = "sve")]
pub fn svrev_s64(op: svint64_t) -> svint64_t;

/// Reverse all elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrev[_u8])
#[target_feature(enable = "sve")]
pub fn svrev_u8(op: svuint8_t) -> svuint8_t;

/// Reverse all elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrev[_u16])
#[target_feature(enable = "sve")]
pub fn svrev_u16(op: svuint16_t) -> svuint16_t;

/// Reverse all elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrev[_u32])
#[target_feature(enable = "sve")]
pub fn svrev_u32(op: svuint32_t) -> svuint32_t;

/// Reverse all elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrev[_u64])
#[target_feature(enable = "sve")]
pub fn svrev_u64(op: svuint64_t) -> svuint64_t;

/// Reverse all elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrev[_b8])
#[target_feature(enable = "sve")]
pub fn svrev_b8(op: svbool_t) -> svbool_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L35234).
