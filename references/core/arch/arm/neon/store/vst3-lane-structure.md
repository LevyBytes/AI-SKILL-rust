# NEON `vst3_lane` for 8- to 32-bit lanes: one structure from one lane

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vst3`

```rust
/// Store multiple 3-element structures from three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst3_lane_f16)
/// ## Safety
///   * Neon intrinsic unsafe
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon")]
pub unsafe fn vst3_lane_f16(a: *mut f16, b: float16x4x3_t, const LANE: i32);

/// Store multiple 3-element structures from three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst3_lane_f32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst3_lane_f32(a: *mut f32, b: float32x2x3_t, const LANE: i32);

/// Store multiple 3-element structures from three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst3_lane_s8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst3_lane_s8(a: *mut i8, b: int8x8x3_t, const LANE: i32);

/// Store multiple 3-element structures from three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst3_lane_s16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst3_lane_s16(a: *mut i16, b: int16x4x3_t, const LANE: i32);

/// Store multiple 3-element structures from three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst3_lane_s32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst3_lane_s32(a: *mut i32, b: int32x2x3_t, const LANE: i32);
```

```rust
/// Store multiple 3-element structures from three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst3_lane_u8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst3_lane_u8(a: *mut u8, b: uint8x8x3_t, const LANE: i32);

/// Store multiple 3-element structures from three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst3_lane_u16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst3_lane_u16(a: *mut u16, b: uint16x4x3_t, const LANE: i32);

/// Store multiple 3-element structures from three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst3_lane_u32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst3_lane_u32(a: *mut u32, b: uint32x2x3_t, const LANE: i32);

/// Store multiple 3-element structures from three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst3_lane_p8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst3_lane_p8(a: *mut u8, b: poly8x8x3_t, const LANE: i32);

/// Store multiple 3-element structures from three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst3_lane_p16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst3_lane_p16(a: *mut u16, b: poly16x4x3_t, const LANE: i32);
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L62691).
