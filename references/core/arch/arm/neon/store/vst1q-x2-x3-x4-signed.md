# NEON `vst1q_s8`, `vst1q_s16` and `vst1q_s32` as `x2`, `x3` and `x4`: storing two to four Q registers

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vst1q`

```rust
/// Store multiple single-element structures from one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_s8_x2)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1q_s8_x2(a: *mut i8, b: int8x16x2_t);

/// Store multiple single-element structures from one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_s8_x3)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1q_s8_x3(a: *mut i8, b: int8x16x3_t);

/// Store multiple single-element structures from one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_s8_x4)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1q_s8_x4(a: *mut i8, b: int8x16x4_t);

/// Store multiple single-element structures from one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_s16_x2)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1q_s16_x2(a: *mut i16, b: int16x8x2_t);

/// Store multiple single-element structures from one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_s16_x3)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1q_s16_x3(a: *mut i16, b: int16x8x3_t);
```

```rust
/// Store multiple single-element structures from one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_s16_x4)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1q_s16_x4(a: *mut i16, b: int16x8x4_t);

/// Store multiple single-element structures from one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_s32_x2)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1q_s32_x2(a: *mut i32, b: int32x4x2_t);

/// Store multiple single-element structures from one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_s32_x3)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1q_s32_x3(a: *mut i32, b: int32x4x3_t);

/// Store multiple single-element structures from one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_s32_x4)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1q_s32_x4(a: *mut i32, b: int32x4x4_t);
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L59345).
