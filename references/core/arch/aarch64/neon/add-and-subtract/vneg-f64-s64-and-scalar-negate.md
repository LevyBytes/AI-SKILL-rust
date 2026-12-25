# AArch64 NEON `vneg` and `vnegq` for `f64` and `s64`, `vnegd_s64` and `vnegh_f16`: negation

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vneg`

```rust
/// Negate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vneg_f64)
#[target_feature(enable = "neon")]
pub fn vneg_f64(a: float64x1_t) -> float64x1_t;

/// Negate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vnegq_f64)
#[target_feature(enable = "neon")]
pub fn vnegq_f64(a: float64x2_t) -> float64x2_t;

/// Negate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vneg_s64)
#[target_feature(enable = "neon")]
pub fn vneg_s64(a: int64x1_t) -> int64x1_t;

/// Negate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vnegq_s64)
#[target_feature(enable = "neon")]
pub fn vnegq_s64(a: int64x2_t) -> int64x2_t;
```

## `vnegd`

```rust
/// Negate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vnegd_s64)
#[target_feature(enable = "neon")]
pub fn vnegd_s64(a: i64) -> i64;
```

## `vnegh`

```rust
/// Negate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vnegh_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vnegh_f16(a: f16) -> f16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L14155).
