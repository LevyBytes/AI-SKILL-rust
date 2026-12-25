# AArch64 NEON `vabs` and `vabsq` for `f64` and `s64`, and `vabsd_s64`: absolute value

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vabs`

```rust
/// Floating-point absolute value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabs_f64)
#[target_feature(enable = "neon")]
pub fn vabs_f64(a: float64x1_t) -> float64x1_t;

/// Floating-point absolute value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabsq_f64)
#[target_feature(enable = "neon")]
pub fn vabsq_f64(a: float64x2_t) -> float64x2_t;

/// Absolute Value (wrapping).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabs_s64)
#[target_feature(enable = "neon")]
pub fn vabs_s64(a: int64x1_t) -> int64x1_t;

/// Absolute Value (wrapping).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabsq_s64)
#[target_feature(enable = "neon")]
pub fn vabsq_s64(a: int64x2_t) -> int64x2_t;
```

## `vabsd`

```rust
/// Absolute Value (wrapping).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabsd_s64)
#[target_feature(enable = "neon")]
pub fn vabsd_s64(a: i64) -> i64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L303).
