# AArch64 NEON `vcvts`: one `f32` to and from 32-bit integers or fixed point

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcvts`

```rust
/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvts_f32_s32)
#[target_feature(enable = "neon")]
pub fn vcvts_f32_s32(a: i32) -> f32;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvts_f32_u32)
#[target_feature(enable = "neon")]
pub fn vcvts_f32_u32(a: u32) -> f32;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvts_n_f32_s32)
#[target_feature(enable = "neon")]
pub fn vcvts_n_f32_s32(a: i32, const N: i32) -> f32;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvts_n_f32_u32)
#[target_feature(enable = "neon")]
pub fn vcvts_n_f32_u32(a: u32, const N: i32) -> f32;

/// Floating-point convert to fixed-point, rounding toward zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvts_n_s32_f32)
#[target_feature(enable = "neon")]
pub fn vcvts_n_s32_f32(a: f32, const N: i32) -> i32;

/// Floating-point convert to fixed-point, rounding toward zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvts_n_u32_f32)
#[target_feature(enable = "neon")]
pub fn vcvts_n_u32_f32(a: f32, const N: i32) -> u32;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvts_s32_f32)
#[target_feature(enable = "neon")]
pub fn vcvts_s32_f32(a: f32) -> i32;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvts_u32_f32)
#[target_feature(enable = "neon")]
pub fn vcvts_u32_f32(a: f32) -> u32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L6244).
