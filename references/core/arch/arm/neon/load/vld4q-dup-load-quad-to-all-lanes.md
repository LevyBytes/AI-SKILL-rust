# NEON `vld4q_dup`: one group of four from memory to all lanes of four Q registers

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vld4q_dup`

```rust
/// Load single 4-element structure and replicate to all lanes of two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld4q_dup_f16)
/// ## Safety
///   * Neon intrinsic unsafe
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub unsafe fn vld4q_dup_f16(a: *const f16) -> float16x8x4_t;

/// Load single 4-element structure and replicate to all lanes of four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld4q_dup_f32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld4q_dup_f32(a: *const f32) -> float32x4x4_t;

/// Load single 4-element structure and replicate to all lanes of four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld4q_dup_s8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld4q_dup_s8(a: *const i8) -> int8x16x4_t;

/// Load single 4-element structure and replicate to all lanes of four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld4q_dup_s16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld4q_dup_s16(a: *const i16) -> int16x8x4_t;

/// Load single 4-element structure and replicate to all lanes of four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld4q_dup_s32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld4q_dup_s32(a: *const i32) -> int32x4x4_t;
```

```rust
/// Load single 4-element structure and replicate to all lanes of four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld4q_dup_u8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld4q_dup_u8(a: *const u8) -> uint8x16x4_t;

/// Load single 4-element structure and replicate to all lanes of four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld4q_dup_u16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld4q_dup_u16(a: *const u16) -> uint16x8x4_t;

/// Load single 4-element structure and replicate to all lanes of four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld4q_dup_u32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld4q_dup_u32(a: *const u32) -> uint32x4x4_t;

/// Load single 4-element structure and replicate to all lanes of four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld4q_dup_p8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld4q_dup_p8(a: *const u8) -> poly8x16x4_t;

/// Load single 4-element structure and replicate to all lanes of four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld4q_dup_p16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld4q_dup_p16(a: *const u16) -> poly16x8x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L25760).
