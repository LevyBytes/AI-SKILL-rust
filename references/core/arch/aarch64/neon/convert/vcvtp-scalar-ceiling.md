# AArch64 NEON `vcvtph`, `vcvtps` and `vcvtpd`: float scalar to integer, toward plus infinity

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcvtph`

```rust
/// Floating-point convert to integer, rounding to plus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtph_s16_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvtph_s16_f16(a: f16) -> i16;

/// Floating-point convert to integer, rounding to plus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtph_s32_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvtph_s32_f16(a: f16) -> i32;

/// Floating-point convert to integer, rounding to plus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtph_s64_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvtph_s64_f16(a: f16) -> i64;

/// Floating-point convert to unsigned integer, rounding to plus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtph_u16_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvtph_u16_f16(a: f16) -> u16;

/// Floating-point convert to unsigned integer, rounding to plus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtph_u32_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvtph_u32_f16(a: f16) -> u32;

/// Floating-point convert to unsigned integer, rounding to plus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtph_u64_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvtph_u64_f16(a: f16) -> u64;
```

## `vcvtps`

```rust
/// Floating-point convert to signed integer, rounding toward plus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtps_s32_f32)
#[target_feature(enable = "neon")]
pub fn vcvtps_s32_f32(a: f32) -> i32;

/// Floating-point convert to unsigned integer, rounding toward plus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtps_u32_f32)
#[target_feature(enable = "neon")]
pub fn vcvtps_u32_f32(a: f32) -> u32;
```

## `vcvtpd`

```rust
/// Floating-point convert to signed integer, rounding toward plus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtpd_s64_f64)
#[target_feature(enable = "neon")]
pub fn vcvtpd_s64_f64(a: f64) -> i64;

/// Floating-point convert to unsigned integer, rounding toward plus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtpd_u64_f64)
#[target_feature(enable = "neon")]
pub fn vcvtpd_u64_f64(a: f64) -> u64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L7494).
