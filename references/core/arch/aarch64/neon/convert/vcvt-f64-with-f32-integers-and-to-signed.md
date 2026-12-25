# AArch64 NEON `vcvt_f32_f64`, `vcvt_f64_f32`, `vcvt_f64_s64`, `vcvt_f64_u64`, `vcvt_s64_f64` and their `_n` forms: conversions of `f64` lanes

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcvt`

```rust
/// Floating-point convert
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvt_f32_f64)
#[target_feature(enable = "neon")]
pub fn vcvt_f32_f64(a: float64x2_t) -> float32x2_t;

/// Floating-point convert to higher precision long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvt_f64_f32)
#[target_feature(enable = "neon")]
pub fn vcvt_f64_f32(a: float32x2_t) -> float64x2_t;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvt_f64_s64)
#[target_feature(enable = "neon")]
pub fn vcvt_f64_s64(a: int64x1_t) -> float64x1_t;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtq_f64_s64)
#[target_feature(enable = "neon")]
pub fn vcvtq_f64_s64(a: int64x2_t) -> float64x2_t;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvt_n_f64_s64)
#[target_feature(enable = "neon")]
pub fn vcvt_n_f64_s64(a: int64x1_t, const N: i32) -> float64x1_t;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtq_n_f64_s64)
#[target_feature(enable = "neon")]
pub fn vcvtq_n_f64_s64(a: int64x2_t, const N: i32) -> float64x2_t;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvt_f64_u64)
#[target_feature(enable = "neon")]
pub fn vcvt_f64_u64(a: uint64x1_t) -> float64x1_t;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtq_f64_u64)
#[target_feature(enable = "neon")]
pub fn vcvtq_f64_u64(a: uint64x2_t) -> float64x2_t;
```

```rust
/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvt_n_f64_u64)
#[target_feature(enable = "neon")]
pub fn vcvt_n_f64_u64(a: uint64x1_t, const N: i32) -> float64x1_t;

/// Fixed-point convert to floating-point
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtq_n_f64_u64)
#[target_feature(enable = "neon")]
pub fn vcvtq_n_f64_u64(a: uint64x2_t, const N: i32) -> float64x2_t;

/// Floating-point convert to fixed-point, rounding toward zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvt_n_s64_f64)
#[target_feature(enable = "neon")]
pub fn vcvt_n_s64_f64(a: float64x1_t, const N: i32) -> int64x1_t;

/// Floating-point convert to fixed-point, rounding toward zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtq_n_s64_f64)
#[target_feature(enable = "neon")]
pub fn vcvtq_n_s64_f64(a: float64x2_t, const N: i32) -> int64x2_t;

/// Floating-point convert to signed fixed-point, rounding toward zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvt_s64_f64)
#[target_feature(enable = "neon")]
pub fn vcvt_s64_f64(a: float64x1_t) -> int64x1_t;

/// Floating-point convert to signed fixed-point, rounding toward zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtq_s64_f64)
#[target_feature(enable = "neon")]
pub fn vcvtq_s64_f64(a: float64x2_t) -> int64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L5573).
