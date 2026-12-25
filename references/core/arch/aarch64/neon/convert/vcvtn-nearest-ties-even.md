# AArch64 NEON `vcvtn` and `vcvtnq`: float to integer, nearest, ties to even

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcvtn`

```rust
/// Floating-point convert to signed integer, rounding to nearest with ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtn_s16_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcvtn_s16_f16(a: float16x4_t) -> int16x4_t;

/// Floating-point convert to signed integer, rounding to nearest with ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtnq_s16_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcvtnq_s16_f16(a: float16x8_t) -> int16x8_t;

/// Floating-point convert to signed integer, rounding to nearest with ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtn_s32_f32)
#[target_feature(enable = "neon")]
pub fn vcvtn_s32_f32(a: float32x2_t) -> int32x2_t;

/// Floating-point convert to signed integer, rounding to nearest with ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtnq_s32_f32)
#[target_feature(enable = "neon")]
pub fn vcvtnq_s32_f32(a: float32x4_t) -> int32x4_t;

/// Floating-point convert to signed integer, rounding to nearest with ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtn_s64_f64)
#[target_feature(enable = "neon")]
pub fn vcvtn_s64_f64(a: float64x1_t) -> int64x1_t;

/// Floating-point convert to signed integer, rounding to nearest with ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtnq_s64_f64)
#[target_feature(enable = "neon")]
pub fn vcvtnq_s64_f64(a: float64x2_t) -> int64x2_t;

/// Floating-point convert to unsigned integer, rounding to nearest with ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtn_u16_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcvtn_u16_f16(a: float16x4_t) -> uint16x4_t;
```

```rust
/// Floating-point convert to unsigned integer, rounding to nearest with ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtnq_u16_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcvtnq_u16_f16(a: float16x8_t) -> uint16x8_t;

/// Floating-point convert to unsigned integer, rounding to nearest with ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtn_u32_f32)
#[target_feature(enable = "neon")]
pub fn vcvtn_u32_f32(a: float32x2_t) -> uint32x2_t;

/// Floating-point convert to unsigned integer, rounding to nearest with ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtnq_u32_f32)
#[target_feature(enable = "neon")]
pub fn vcvtnq_u32_f32(a: float32x4_t) -> uint32x4_t;

/// Floating-point convert to unsigned integer, rounding to nearest with ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtn_u64_f64)
#[target_feature(enable = "neon")]
pub fn vcvtn_u64_f64(a: float64x1_t) -> uint64x1_t;

/// Floating-point convert to unsigned integer, rounding to nearest with ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtnq_u64_f64)
#[target_feature(enable = "neon")]
pub fn vcvtnq_u64_f64(a: float64x2_t) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L6936).
