# AArch64 NEON `vrecpe_f64`, `vrecpeq_f64`, `vrecped`, `vrecpes` and `vrecpeh`: reciprocal estimate

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vrecpe`

```rust
/// Reciprocal estimate.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrecpe_f64)
#[target_feature(enable = "neon")]
pub fn vrecpe_f64(a: float64x1_t) -> float64x1_t;

/// Reciprocal estimate.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrecpeq_f64)
#[target_feature(enable = "neon")]
pub fn vrecpeq_f64(a: float64x2_t) -> float64x2_t;
```

## `vrecped`

```rust
/// Reciprocal estimate.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrecped_f64)
#[target_feature(enable = "neon")]
pub fn vrecped_f64(a: f64) -> f64;
```

## `vrecpes`

```rust
/// Reciprocal estimate.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrecpes_f32)
#[target_feature(enable = "neon")]
pub fn vrecpes_f32(a: f32) -> f32;
```

## `vrecpeh`

```rust
/// Reciprocal estimate.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrecpeh_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vrecpeh_f16(a: f16) -> f16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L20984).
