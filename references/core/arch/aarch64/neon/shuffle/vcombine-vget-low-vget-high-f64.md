# AArch64 NEON `vcombine_f64`, `vget_low_f64` and `vget_high_f64`: halves of `float64x2_t`

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcombine`

```rust
/// Join two smaller vectors into a single larger vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcombine_f64)
#[target_feature(enable = "neon")]
pub fn vcombine_f64(a: float64x1_t, b: float64x1_t) -> float64x2_t;
```

## `vget_high`

```rust
/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vget_high_f64)
#[target_feature(enable = "neon")]
pub fn vget_high_f64(a: float64x2_t) -> float64x1_t;
```

## `vget_low`

```rust
/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vget_low_f64)
#[target_feature(enable = "neon")]
pub fn vget_low_f64(a: float64x2_t) -> float64x1_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L4590).
