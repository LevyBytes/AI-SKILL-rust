# NEON `vld2` for floats, signed integers and polynomials: two-element structures

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vld2`

```rust
/// Load single 2-element structure and replicate to all lanes of two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld2_f16)
/// ## Safety
///   * Neon intrinsic unsafe
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon")]
pub unsafe fn vld2_f16(a: *const f16) -> float16x4x2_t;

/// Load multiple 2-element structures to two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld2_f32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld2_f32(a: *const f32) -> float32x2x2_t;

/// Load multiple 2-element structures to two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld2_s8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld2_s8(a: *const i8) -> int8x8x2_t;

/// Load multiple 2-element structures to two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld2_s16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld2_s16(a: *const i16) -> int16x4x2_t;

/// Load multiple 2-element structures to two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld2_s32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld2_s32(a: *const i32) -> int32x2x2_t;
```

```rust
/// Load multiple 2-element structures to two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld2_s64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld2_s64(a: *const i64) -> int64x1x2_t;

/// Load multiple 2-element structures to two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld2_p64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon,aes")]
pub unsafe fn vld2_p64(a: *const u64) -> poly64x1x2_t;

/// Load multiple 2-element structures to two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld2_p8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld2_p8(a: *const u8) -> poly8x8x2_t;

/// Load multiple 2-element structures to two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld2_p16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld2_p16(a: *const u16) -> poly16x4x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L22483).
