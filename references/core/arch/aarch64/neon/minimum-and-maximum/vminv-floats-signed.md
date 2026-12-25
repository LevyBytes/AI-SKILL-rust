# AArch64 NEON `vminv` and `vminvq` for floats and signed integers: minimum across a vector

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vminv`

```rust
/// Floating-point minimum number across vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminv_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vminv_f16(a: float16x4_t) -> f16;

/// Floating-point minimum number across vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminvq_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vminvq_f16(a: float16x8_t) -> f16;

/// Horizontal vector min.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminv_f32)
#[target_feature(enable = "neon")]
pub fn vminv_f32(a: float32x2_t) -> f32;

/// Horizontal vector min.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminvq_f32)
#[target_feature(enable = "neon")]
pub fn vminvq_f32(a: float32x4_t) -> f32;

/// Horizontal vector min.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminvq_f64)
#[target_feature(enable = "neon")]
pub fn vminvq_f64(a: float64x2_t) -> f64;

/// Horizontal vector min.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminv_s8)
#[target_feature(enable = "neon")]
pub fn vminv_s8(a: int8x8_t) -> i8;

/// Horizontal vector min.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminvq_s8)
#[target_feature(enable = "neon")]
pub fn vminvq_s8(a: int8x16_t) -> i8;
```

```rust
/// Horizontal vector min.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminv_s16)
#[target_feature(enable = "neon")]
pub fn vminv_s16(a: int16x4_t) -> i16;

/// Horizontal vector min.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminvq_s16)
#[target_feature(enable = "neon")]
pub fn vminvq_s16(a: int16x8_t) -> i16;

/// Horizontal vector min.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminv_s32)
#[target_feature(enable = "neon")]
pub fn vminv_s32(a: int32x2_t) -> i32;

/// Horizontal vector min.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminvq_s32)
#[target_feature(enable = "neon")]
pub fn vminvq_s32(a: int32x4_t) -> i32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L12603).
