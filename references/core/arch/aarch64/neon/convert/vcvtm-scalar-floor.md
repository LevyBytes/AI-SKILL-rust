# AArch64 NEON `vcvtmh`, `vcvtms` and `vcvtmd`: float scalar to integer, toward minus infinity

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcvtmh`

```rust
/// Floating-point convert to integer, rounding towards minus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtmh_s16_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvtmh_s16_f16(a: f16) -> i16;

/// Floating-point convert to integer, rounding towards minus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtmh_s32_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvtmh_s32_f16(a: f16) -> i32;

/// Floating-point convert to integer, rounding towards minus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtmh_s64_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvtmh_s64_f16(a: f16) -> i64;

/// Floating-point convert to unsigned integer, rounding towards minus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtmh_u16_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvtmh_u16_f16(a: f16) -> u16;

/// Floating-point convert to unsigned integer, rounding towards minus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtmh_u32_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvtmh_u32_f16(a: f16) -> u32;

/// Floating-point convert to unsigned integer, rounding towards minus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtmh_u64_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvtmh_u64_f16(a: f16) -> u64;
```

## `vcvtms`

```rust
/// Floating-point convert to signed integer, rounding toward minus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtms_s32_f32)
#[target_feature(enable = "neon")]
pub fn vcvtms_s32_f32(a: f32) -> i32;

/// Floating-point convert to unsigned integer, rounding toward minus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtms_u32_f32)
#[target_feature(enable = "neon")]
pub fn vcvtms_u32_f32(a: f32) -> u32;
```

## `vcvtmd`

```rust
/// Floating-point convert to signed integer, rounding toward minus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtmd_s64_f64)
#[target_feature(enable = "neon")]
pub fn vcvtmd_s64_f64(a: f64) -> i64;

/// Floating-point convert to unsigned integer, rounding toward minus infinity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtmd_u64_f64)
#[target_feature(enable = "neon")]
pub fn vcvtmd_u64_f64(a: f64) -> u64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L6770).
