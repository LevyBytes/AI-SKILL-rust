# NEON `vld3q` for 8- to 32-bit lanes: three-element structures

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vld3q`

```rust
/// Load single 3-element structure and replicate to all lanes of two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld3q_f16)
/// ## Safety
///   * Neon intrinsic unsafe
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon")]
pub unsafe fn vld3q_f16(a: *const f16) -> float16x8x3_t;

/// Load multiple 3-element structures to three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld3q_f32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld3q_f32(a: *const f32) -> float32x4x3_t;

/// Load multiple 3-element structures to three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld3q_s8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld3q_s8(a: *const i8) -> int8x16x3_t;

/// Load multiple 3-element structures to three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld3q_s16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld3q_s16(a: *const i16) -> int16x8x3_t;

/// Load multiple 3-element structures to three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld3q_s32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld3q_s32(a: *const i32) -> int32x4x3_t;
```

```rust
/// Load multiple 3-element structures to three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld3q_u8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld3q_u8(a: *const u8) -> uint8x16x3_t;

/// Load multiple 3-element structures to three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld3q_u16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld3q_u16(a: *const u16) -> uint16x8x3_t;

/// Load multiple 3-element structures to three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld3q_u32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld3q_u32(a: *const u32) -> uint32x4x3_t;

/// Load multiple 3-element structures to three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld3q_p8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld3q_p8(a: *const u8) -> poly8x16x3_t;

/// Load multiple 3-element structures to three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld3q_p16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld3q_p16(a: *const u16) -> poly16x8x3_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L24475).
