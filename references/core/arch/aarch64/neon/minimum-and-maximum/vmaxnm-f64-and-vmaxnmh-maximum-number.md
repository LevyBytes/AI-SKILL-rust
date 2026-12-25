# AArch64 NEON `vmaxnm_f64`, `vmaxnmq_f64` and `vmaxnmh_f16`: maximum number

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmaxnm`

```rust
/// Floating-point Maximum Number (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxnm_f64)
#[target_feature(enable = "neon")]
pub fn vmaxnm_f64(a: float64x1_t, b: float64x1_t) -> float64x1_t;

/// Floating-point Maximum Number (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxnmq_f64)
#[target_feature(enable = "neon")]
pub fn vmaxnmq_f64(a: float64x2_t, b: float64x2_t) -> float64x2_t;
```

## `vmaxnmh`

```rust
/// Floating-point Maximum Number
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxnmh_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vmaxnmh_f16(a: f16, b: f16) -> f16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L12101).
