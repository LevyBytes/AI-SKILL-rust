# AArch64 NEON `vcvtnh`, `vcvtns` and `vcvtnd`: float scalar to integer, nearest, ties to even

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcvtnh`

```rust
/// Floating-point convert to integer, rounding to nearest with ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtnh_s16_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvtnh_s16_f16(a: f16) -> i16;

/// Floating-point convert to integer, rounding to nearest with ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtnh_s32_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvtnh_s32_f16(a: f16) -> i32;

/// Floating-point convert to integer, rounding to nearest with ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtnh_s64_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvtnh_s64_f16(a: f16) -> i64;

/// Floating-point convert to unsigned integer, rounding to nearest with ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtnh_u16_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvtnh_u16_f16(a: f16) -> u16;

/// Floating-point convert to unsigned integer, rounding to nearest with ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtnh_u32_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvtnh_u32_f16(a: f16) -> u32;

/// Floating-point convert to unsigned integer, rounding to nearest with ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtnh_u64_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvtnh_u64_f16(a: f16) -> u64;
```

## `vcvtns`

```rust
/// Floating-point convert to signed integer, rounding to nearest with ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtns_s32_f32)
#[target_feature(enable = "neon")]
pub fn vcvtns_s32_f32(a: f32) -> i32;

/// Floating-point convert to unsigned integer, rounding to nearest with ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtns_u32_f32)
#[target_feature(enable = "neon")]
pub fn vcvtns_u32_f32(a: f32) -> u32;
```

## `vcvtnd`

```rust
/// Floating-point convert to signed integer, rounding to nearest with ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtnd_s64_f64)
#[target_feature(enable = "neon")]
pub fn vcvtnd_s64_f64(a: f64) -> i64;

/// Floating-point convert to unsigned integer, rounding to nearest with ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtnd_u64_f64)
#[target_feature(enable = "neon")]
pub fn vcvtnd_u64_f64(a: f64) -> u64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L7132).
