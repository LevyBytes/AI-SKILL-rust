# SVE: an uninitialized tuple of four vectors with `svundef4`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svundef4`

```rust
/// Create an uninitialized tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef4_f32)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef4_f32() -> svfloat32x4_t;

/// Create an uninitialized tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef4_f64)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef4_f64() -> svfloat64x4_t;

/// Create an uninitialized tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef4_s8)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef4_s8() -> svint8x4_t;

/// Create an uninitialized tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef4_s16)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef4_s16() -> svint16x4_t;

/// Create an uninitialized tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef4_s32)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef4_s32() -> svint32x4_t;
```

```rust
/// Create an uninitialized tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef4_s64)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef4_s64() -> svint64x4_t;

/// Create an uninitialized tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef4_u8)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef4_u8() -> svuint8x4_t;

/// Create an uninitialized tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef4_u16)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef4_u16() -> svuint16x4_t;

/// Create an uninitialized tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef4_u32)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef4_u32() -> svuint32x4_t;

/// Create an uninitialized tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef4_u64)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef4_u64() -> svuint64x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L43044).
