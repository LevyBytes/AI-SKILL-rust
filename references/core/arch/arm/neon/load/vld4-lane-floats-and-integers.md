# NEON `vld4_lane` for floats and integers: one structure into one lane

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vld4`

```rust
/// Load multiple 4-element structures to two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld4_lane_f16)
/// ## Safety
///   * Neon intrinsic unsafe
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub unsafe fn vld4_lane_f16(
    a: *const f16,
    b: float16x4x4_t,
    const LANE: i32,
) -> float16x4x4_t;

/// Load multiple 4-element structures to four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld4_lane_f32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld4_lane_f32(
    a: *const f32,
    b: float32x2x4_t,
    const LANE: i32,
) -> float32x2x4_t;

/// Load multiple 4-element structures to four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld4_lane_s8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld4_lane_s8(a: *const i8, b: int8x8x4_t, const LANE: i32) -> int8x8x4_t;

/// Load multiple 4-element structures to four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld4_lane_s16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld4_lane_s16(a: *const i16, b: int16x4x4_t, const LANE: i32) -> int16x4x4_t;
```

```rust
/// Load multiple 4-element structures to four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld4_lane_s32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld4_lane_s32(a: *const i32, b: int32x2x4_t, const LANE: i32) -> int32x2x4_t;

/// Load multiple 4-element structures to four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld4_lane_u8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld4_lane_u8(a: *const u8, b: uint8x8x4_t, const LANE: i32) -> uint8x8x4_t;

/// Load multiple 4-element structures to four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld4_lane_u16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld4_lane_u16(
    a: *const u16,
    b: uint16x4x4_t,
    const LANE: i32,
) -> uint16x4x4_t;

/// Load multiple 4-element structures to four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld4_lane_u32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld4_lane_u32(
    a: *const u32,
    b: uint32x2x4_t,
    const LANE: i32,
) -> uint32x2x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L26723).
