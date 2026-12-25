# AArch64 NEON `vst1q` for floats, signed and unsigned integers: storing one Q register

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vst1q`

```rust
/// Store multiple single-element structures from one, two, three, or four registers.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_f16)
/// ## Safety
///   * Neon intrinsic unsafe
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub unsafe fn vst1q_f16(ptr: *mut f16, a: float16x8_t);

/// Store multiple single-element structures from one, two, three, or four registers.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_f32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1q_f32(ptr: *mut f32, a: float32x4_t);

/// Store multiple single-element structures from one, two, three, or four registers.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_f64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1q_f64(ptr: *mut f64, a: float64x2_t);

/// Store multiple single-element structures from one, two, three, or four registers.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_s8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1q_s8(ptr: *mut i8, a: int8x16_t);

/// Store multiple single-element structures from one, two, three, or four registers.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_s16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1q_s16(ptr: *mut i16, a: int16x8_t);
```

```rust
/// Store multiple single-element structures from one, two, three, or four registers.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_s32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1q_s32(ptr: *mut i32, a: int32x4_t);

/// Store multiple single-element structures from one, two, three, or four registers.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_s64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1q_s64(ptr: *mut i64, a: int64x2_t);

/// Store multiple single-element structures from one, two, three, or four registers.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_u8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1q_u8(ptr: *mut u8, a: uint8x16_t);

/// Store multiple single-element structures from one, two, three, or four registers.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_u16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1q_u16(ptr: *mut u16, a: uint16x8_t);

/// Store multiple single-element structures from one, two, three, or four registers.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_u32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1q_u32(ptr: *mut u32, a: uint32x4_t);
```

```rust
/// Store multiple single-element structures from one, two, three, or four registers.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_u64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1q_u64(ptr: *mut u64, a: uint64x2_t);
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L24638).
