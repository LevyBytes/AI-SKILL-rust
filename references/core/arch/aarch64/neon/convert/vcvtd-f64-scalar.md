# AArch64 NEON `vcvtd`: one `f64` to and from 64-bit integers or fixed point

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcvtd`

```rust
/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtd_f64_s64)
#[target_feature(enable = "neon")]
pub fn vcvtd_f64_s64(a: i64) -> f64;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtd_f64_u64)
#[target_feature(enable = "neon")]
pub fn vcvtd_f64_u64(a: u64) -> f64;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtd_n_f64_s64)
#[target_feature(enable = "neon")]
pub fn vcvtd_n_f64_s64(a: i64, const N: i32) -> f64;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtd_n_f64_u64)
#[target_feature(enable = "neon")]
pub fn vcvtd_n_f64_u64(a: u64, const N: i32) -> f64;

/// Floating-point convert to fixed-point, rounding toward zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtd_n_s64_f64)
#[target_feature(enable = "neon")]
pub fn vcvtd_n_s64_f64(a: f64, const N: i32) -> i64;

/// Floating-point convert to fixed-point, rounding toward zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtd_n_u64_f64)
#[target_feature(enable = "neon")]
pub fn vcvtd_n_u64_f64(a: f64, const N: i32) -> u64;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtd_s64_f64)
#[target_feature(enable = "neon")]
pub fn vcvtd_s64_f64(a: f64) -> i64;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtd_u64_f64)
#[target_feature(enable = "neon")]
pub fn vcvtd_u64_f64(a: f64) -> u64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L6235).
