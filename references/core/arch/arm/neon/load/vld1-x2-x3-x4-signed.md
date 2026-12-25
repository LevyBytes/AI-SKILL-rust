# NEON `vld1_s8`, `vld1_s16` and `vld1_s32` as `x2`, `x3` and `x4`: loading two to four D registers

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vld1`

```rust
/// Load multiple single-element structures to one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1_s8_x2)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1_s8_x2(a: *const i8) -> int8x8x2_t;

/// Load multiple single-element structures to one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1_s8_x3)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1_s8_x3(a: *const i8) -> int8x8x3_t;

/// Load multiple single-element structures to one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1_s8_x4)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1_s8_x4(a: *const i8) -> int8x8x4_t;

/// Load multiple single-element structures to one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1_s16_x2)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1_s16_x2(a: *const i16) -> int16x4x2_t;

/// Load multiple single-element structures to one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1_s16_x3)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1_s16_x3(a: *const i16) -> int16x4x3_t;
```

```rust
/// Load multiple single-element structures to one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1_s16_x4)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1_s16_x4(a: *const i16) -> int16x4x4_t;

/// Load multiple single-element structures to one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1_s32_x2)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1_s32_x2(a: *const i32) -> int32x2x2_t;

/// Load multiple single-element structures to one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1_s32_x3)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1_s32_x3(a: *const i32) -> int32x2x3_t;

/// Load multiple single-element structures to one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1_s32_x4)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1_s32_x4(a: *const i32) -> int32x2x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L20212).
