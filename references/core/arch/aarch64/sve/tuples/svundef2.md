# SVE: an uninitialized tuple of two vectors with `svundef2`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svundef2`

```rust
/// Create an uninitialized tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef2_f32)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef2_f32() -> svfloat32x2_t;

/// Create an uninitialized tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef2_f64)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef2_f64() -> svfloat64x2_t;

/// Create an uninitialized tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef2_s8)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef2_s8() -> svint8x2_t;

/// Create an uninitialized tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef2_s16)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef2_s16() -> svint16x2_t;

/// Create an uninitialized tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef2_s32)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef2_s32() -> svint32x2_t;
```

```rust
/// Create an uninitialized tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef2_s64)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef2_s64() -> svint64x2_t;

/// Create an uninitialized tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef2_u8)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef2_u8() -> svuint8x2_t;

/// Create an uninitialized tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef2_u16)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef2_u16() -> svuint16x2_t;

/// Create an uninitialized tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef2_u32)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef2_u32() -> svuint32x2_t;

/// Create an uninitialized tuple of two vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef2_u64)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef2_u64() -> svuint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L42844).
