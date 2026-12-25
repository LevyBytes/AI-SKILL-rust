# SVE: an uninitialized vector with `svundef`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svundef`

```rust
/// Create an uninitialized vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef_f32)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef_f32() -> svfloat32_t;

/// Create an uninitialized vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef_f64)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef_f64() -> svfloat64_t;

/// Create an uninitialized vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef_s8)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef_s8() -> svint8_t;

/// Create an uninitialized vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef_s16)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef_s16() -> svint16_t;

/// Create an uninitialized vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef_s32)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef_s32() -> svint32_t;
```

```rust
/// Create an uninitialized vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef_s64)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef_s64() -> svint64_t;

/// Create an uninitialized vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef_u8)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef_u8() -> svuint8_t;

/// Create an uninitialized vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef_u16)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef_u16() -> svuint16_t;

/// Create an uninitialized vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef_u32)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef_u32() -> svuint32_t;

/// Create an uninitialized vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svundef_u64)
/// ## Safety
///   * This creates an uninitialized value, and may be unsound (like [`core::mem::uninitialized`]).
#[target_feature(enable = "sve")]
pub unsafe fn svundef_u64() -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L43184).
