# AArch64 NEON `vcvtp` and `vcvtpq`: float to integer, toward plus infinity

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcvtp`

```rust
/// Floating-point convert to signed integer, rounding to plus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtp_s16_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcvtp_s16_f16(a: float16x4_t) -> int16x4_t;

/// Floating-point convert to signed integer, rounding to plus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtpq_s16_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcvtpq_s16_f16(a: float16x8_t) -> int16x8_t;

/// Floating-point convert to signed integer, rounding toward plus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtp_s32_f32)
#[target_feature(enable = "neon")]
pub fn vcvtp_s32_f32(a: float32x2_t) -> int32x2_t;

/// Floating-point convert to signed integer, rounding toward plus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtpq_s32_f32)
#[target_feature(enable = "neon")]
pub fn vcvtpq_s32_f32(a: float32x4_t) -> int32x4_t;

/// Floating-point convert to signed integer, rounding toward plus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtp_s64_f64)
#[target_feature(enable = "neon")]
pub fn vcvtp_s64_f64(a: float64x1_t) -> int64x1_t;

/// Floating-point convert to signed integer, rounding toward plus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtpq_s64_f64)
#[target_feature(enable = "neon")]
pub fn vcvtpq_s64_f64(a: float64x2_t) -> int64x2_t;

/// Floating-point convert to unsigned integer, rounding to plus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtp_u16_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcvtp_u16_f16(a: float16x4_t) -> uint16x4_t;
```

```rust
/// Floating-point convert to unsigned integer, rounding to plus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtpq_u16_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcvtpq_u16_f16(a: float16x8_t) -> uint16x8_t;

/// Floating-point convert to unsigned integer, rounding toward plus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtp_u32_f32)
#[target_feature(enable = "neon")]
pub fn vcvtp_u32_f32(a: float32x2_t) -> uint32x2_t;

/// Floating-point convert to unsigned integer, rounding toward plus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtpq_u32_f32)
#[target_feature(enable = "neon")]
pub fn vcvtpq_u32_f32(a: float32x4_t) -> uint32x4_t;

/// Floating-point convert to unsigned integer, rounding toward plus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtp_u64_f64)
#[target_feature(enable = "neon")]
pub fn vcvtp_u64_f64(a: float64x1_t) -> uint64x1_t;

/// Floating-point convert to unsigned integer, rounding toward plus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtpq_u64_f64)
#[target_feature(enable = "neon")]
pub fn vcvtpq_u64_f64(a: float64x2_t) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L7298).
