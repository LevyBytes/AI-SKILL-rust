# SVE: an uninitialized tuple of three vectors with `svundef3`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svundef3`

```rust
/// Create an uninitialized tuple of three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef3_f32)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef3_f32() -> svfloat32x3_t;

/// Create an uninitialized tuple of three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef3_f64)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef3_f64() -> svfloat64x3_t;

/// Create an uninitialized tuple of three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef3_s8)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef3_s8() -> svint8x3_t;

/// Create an uninitialized tuple of three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef3_s16)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef3_s16() -> svint16x3_t;

/// Create an uninitialized tuple of three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef3_s32)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef3_s32() -> svint32x3_t;
```

```rust
/// Create an uninitialized tuple of three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef3_s64)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef3_s64() -> svint64x3_t;

/// Create an uninitialized tuple of three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef3_u8)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef3_u8() -> svuint8x3_t;

/// Create an uninitialized tuple of three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef3_u16)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef3_u16() -> svuint16x3_t;

/// Create an uninitialized tuple of three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef3_u32)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef3_u32() -> svuint32x3_t;

/// Create an uninitialized tuple of three vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef3_u64)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef3_u64() -> svuint64x3_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L42944).
