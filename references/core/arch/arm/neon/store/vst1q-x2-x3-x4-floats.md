# NEON `vst1q_f16_x2` to `x4` and `vst1q_f32_x2` to `x4`: storing two to four Q registers

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vst1q`

```rust
/// Store multiple single-element structures to one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_f16_x2)
/// ## Safety
///   * Neon intrinsic unsafe
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub unsafe fn vst1q_f16_x2(a: *mut f16, b: float16x8x2_t);

/// Store multiple single-element structures to one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_f16_x3)
/// ## Safety
///   * Neon intrinsic unsafe
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub unsafe fn vst1q_f16_x3(a: *mut f16, b: float16x8x3_t);

/// Store multiple single-element structures to one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_f16_x4)
/// ## Safety
///   * Neon intrinsic unsafe
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub unsafe fn vst1q_f16_x4(a: *mut f16, b: float16x8x4_t);

/// Store multiple single-element structures to one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_f32_x2)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1q_f32_x2(a: *mut f32, b: float32x4x2_t);

/// Store multiple single-element structures to one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_f32_x3)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1q_f32_x3(a: *mut f32, b: float32x4x3_t);
```

```rust
/// Store multiple single-element structures to one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_f32_x4)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1q_f32_x4(a: *mut f32, b: float32x4x4_t);
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L57838).
