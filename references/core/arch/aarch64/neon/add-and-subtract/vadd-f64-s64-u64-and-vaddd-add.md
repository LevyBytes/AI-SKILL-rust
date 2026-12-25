# AArch64 NEON `vadd_f64`, `vaddq_f64`, `vadd_s64`, `vadd_u64` and scalar `vaddd`: add

AArch64 NEON lane and copy intrinsics, `std::arch::aarch64`. Stable since 1.59.0.

## `vadd`

```rust
/// Vector add.
#[target_feature(enable = "neon")]
pub fn vadd_f64(a: float64x1_t, b: float64x1_t) -> float64x1_t;

/// Vector add.
#[target_feature(enable = "neon")]
pub fn vaddq_f64(a: float64x2_t, b: float64x2_t) -> float64x2_t;

/// Vector add.
#[target_feature(enable = "neon")]
pub fn vadd_s64(a: int64x1_t, b: int64x1_t) -> int64x1_t;

/// Vector add.
#[target_feature(enable = "neon")]
pub fn vadd_u64(a: uint64x1_t, b: uint64x1_t) -> uint64x1_t;
```

## `vaddd`

```rust
/// Vector add.
#[target_feature(enable = "neon")]
pub fn vaddd_s64(a: i64, b: i64) -> i64;

/// Vector add.
#[target_feature(enable = "neon")]
pub fn vaddd_u64(a: u64, b: u64) -> u64;
```

Source: [`neon`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/mod.rs#L191).
