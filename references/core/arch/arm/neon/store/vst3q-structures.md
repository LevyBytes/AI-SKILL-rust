# NEON `vst3q` for 8- to 32-bit lanes: three-element structures

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vst3q`

```rust
/// Store multiple 3-element structures from three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst3q_f16)
/// ## Safety
///   * Neon intrinsic unsafe
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon")]
pub unsafe fn vst3q_f16(a: *mut f16, b: float16x8x3_t);

/// Store multiple 3-element structures from three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst3q_f32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst3q_f32(a: *mut f32, b: float32x4x3_t);

/// Store multiple 3-element structures from three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst3q_s8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst3q_s8(a: *mut i8, b: int8x16x3_t);

/// Store multiple 3-element structures from three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst3q_s16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst3q_s16(a: *mut i16, b: int16x8x3_t);

/// Store multiple 3-element structures from three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst3q_s32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst3q_s32(a: *mut i32, b: int32x4x3_t);
```

```rust
/// Store multiple 3-element structures from three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst3q_u8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst3q_u8(a: *mut u8, b: uint8x16x3_t);

/// Store multiple 3-element structures from three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst3q_u16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst3q_u16(a: *mut u16, b: uint16x8x3_t);

/// Store multiple 3-element structures from three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst3q_u32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst3q_u32(a: *mut u32, b: uint32x4x3_t);

/// Store multiple 3-element structures from three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst3q_p8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst3q_p8(a: *mut u8, b: poly8x16x3_t);

/// Store multiple 3-element structures from three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst3q_p16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst3q_p16(a: *mut u16, b: poly16x8x3_t);
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L62421).
