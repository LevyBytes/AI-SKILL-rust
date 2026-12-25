# AArch64 NEON `vcvt_u64_f64`, `vcvtq_u64_f64` and `vcvt_n_u64_f64`: doubles to unsigned integers

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcvt`

```rust
/// Floating-point convert to fixed-point, rounding toward zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvt_n_u64_f64)
#[target_feature(enable = "neon")]
pub fn vcvt_n_u64_f64(a: float64x1_t, const N: i32) -> uint64x1_t;

/// Floating-point convert to fixed-point, rounding toward zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtq_n_u64_f64)
#[target_feature(enable = "neon")]
pub fn vcvtq_n_u64_f64(a: float64x2_t, const N: i32) -> uint64x2_t;

/// Floating-point convert to unsigned fixed-point, rounding toward zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvt_u64_f64)
#[target_feature(enable = "neon")]
pub fn vcvt_u64_f64(a: float64x1_t) -> uint64x1_t;

/// Floating-point convert to unsigned fixed-point, rounding toward zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtq_u64_f64)
#[target_feature(enable = "neon")]
pub fn vcvtq_u64_f64(a: float64x2_t) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L5774).
