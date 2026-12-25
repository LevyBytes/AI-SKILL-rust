# NEON `vld1q_dup` for floats, signed integers and polynomials: load and broadcast

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vld1q_dup`

```rust
/// Load one single-element structure and replicate to all lanes of one register
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1q_dup_f16)
/// ## Safety
///   * Neon intrinsic unsafe
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon")]
pub unsafe fn vld1q_dup_f16(ptr: *const f16) -> float16x8_t;

/// Load one single-element structure and Replicate to all lanes (of one register).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1q_dup_f32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1q_dup_f32(ptr: *const f32) -> float32x4_t;

/// Load one single-element structure and Replicate to all lanes (of one register).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1q_dup_p16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1q_dup_p16(ptr: *const u16) -> poly16x8_t;

/// Load one single-element structure and Replicate to all lanes (of one register).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1q_dup_p8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1q_dup_p8(ptr: *const u8) -> poly8x16_t;

/// Load one single-element structure and Replicate to all lanes (of one register).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1q_dup_p64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon,aes")]
pub unsafe fn vld1q_dup_p64(ptr: *const u64) -> poly64x2_t;
```

```rust
/// Load one single-element structure and Replicate to all lanes (of one register).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1q_dup_s16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1q_dup_s16(ptr: *const i16) -> int16x8_t;

/// Load one single-element structure and Replicate to all lanes (of one register).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1q_dup_s32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1q_dup_s32(ptr: *const i32) -> int32x4_t;

/// Load one single-element structure and Replicate to all lanes (of one register).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1q_dup_s64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1q_dup_s64(ptr: *const i64) -> int64x2_t;

/// Load one single-element structure and Replicate to all lanes (of one register).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1q_dup_s8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1q_dup_s8(ptr: *const i8) -> int8x16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L18257).
