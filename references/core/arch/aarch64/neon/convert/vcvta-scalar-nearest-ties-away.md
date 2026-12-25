# AArch64 NEON `vcvtah`, `vcvtas` and `vcvtad`: float scalar to integer, nearest, ties away from zero

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcvtah`

```rust
/// Floating-point convert to integer, rounding to nearest with ties to away
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtah_s16_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvtah_s16_f16(a: f16) -> i16;

/// Floating-point convert to integer, rounding to nearest with ties to away
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtah_s32_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvtah_s32_f16(a: f16) -> i32;

/// Floating-point convert to integer, rounding to nearest with ties to away
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtah_s64_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvtah_s64_f16(a: f16) -> i64;

/// Floating-point convert to integer, rounding to nearest with ties to away
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtah_u16_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvtah_u16_f16(a: f16) -> u16;

/// Floating-point convert to integer, rounding to nearest with ties to away
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtah_u32_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvtah_u32_f16(a: f16) -> u32;

/// Floating-point convert to integer, rounding to nearest with ties to away
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtah_u64_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvtah_u64_f16(a: f16) -> u64;
```

## `vcvtas`

```rust
/// Floating-point convert to integer, rounding to nearest with ties to away
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtas_s32_f32)
#[target_feature(enable = "neon")]
pub fn vcvtas_s32_f32(a: f32) -> i32;

/// Floating-point convert to integer, rounding to nearest with ties to away
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtas_u32_f32)
#[target_feature(enable = "neon")]
pub fn vcvtas_u32_f32(a: f32) -> u32;
```

## `vcvtad`

```rust
/// Floating-point convert to integer, rounding to nearest with ties to away
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtad_s64_f64)
#[target_feature(enable = "neon")]
pub fn vcvtad_s64_f64(a: f64) -> i64;

/// Floating-point convert to integer, rounding to nearest with ties to away
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtad_u64_f64)
#[target_feature(enable = "neon")]
pub fn vcvtad_u64_f64(a: f64) -> u64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L6070).
