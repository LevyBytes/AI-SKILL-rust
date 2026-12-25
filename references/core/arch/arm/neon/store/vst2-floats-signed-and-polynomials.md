# NEON `vst2` for floats, signed integers and polynomials: two-element structures

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vst2`

```rust
/// Store multiple 2-element structures from two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst2_f16)
/// ## Safety
///   * Neon intrinsic unsafe
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon")]
pub unsafe fn vst2_f16(a: *mut f16, b: float16x4x2_t);

/// Store multiple 2-element structures from two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst2_f32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst2_f32(a: *mut f32, b: float32x2x2_t);

/// Store multiple 2-element structures from two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst2_s8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst2_s8(a: *mut i8, b: int8x8x2_t);

/// Store multiple 2-element structures from two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst2_s16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst2_s16(a: *mut i16, b: int16x4x2_t);

/// Store multiple 2-element structures from two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst2_s32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst2_s32(a: *mut i32, b: int32x2x2_t);
```

```rust
/// Store multiple 2-element structures from two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst2_s64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst2_s64(a: *mut i64, b: int64x1x2_t);

/// Store multiple 2-element structures from two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst2_p64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon,aes")]
pub unsafe fn vst2_p64(a: *mut u64, b: poly64x1x2_t);

/// Store multiple 2-element structures from two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst2_p8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst2_p8(a: *mut u8, b: poly8x8x2_t);

/// Store multiple 2-element structures from two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst2_p16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst2_p16(a: *mut u16, b: poly16x4x2_t);
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L61197).
