# AArch64 NEON `vcvth_f16_s16` to `vcvth_f16_u64` and `vcvth_n_f16_s16` to `vcvth_n_f16_u64`: an integer to an `f16` scalar

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcvth`

```rust
/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvth_f16_s16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvth_f16_s16(a: i16) -> f16;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvth_f16_s32)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvth_f16_s32(a: i32) -> f16;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvth_f16_s64)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvth_f16_s64(a: i64) -> f16;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvth_n_f16_s16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvth_n_f16_s16(a: i16, const N: i32) -> f16;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvth_n_f16_s32)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvth_n_f16_s32(a: i32, const N: i32) -> f16;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvth_n_f16_s64)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvth_n_f16_s64(a: i64, const N: i32) -> f16;
```

```rust
/// Unsigned fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvth_f16_u16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvth_f16_u16(a: u16) -> f16;

/// Unsigned fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvth_f16_u32)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvth_f16_u32(a: u32) -> f16;

/// Unsigned fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvth_f16_u64)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvth_f16_u64(a: u64) -> f16;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvth_n_f16_u16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvth_n_f16_u16(a: u16, const N: i32) -> f16;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvth_n_f16_u32)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvth_n_f16_u32(a: u32, const N: i32) -> f16;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvth_n_f16_u64)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcvth_n_f16_u64(a: u64, const N: i32) -> f16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L6254).
