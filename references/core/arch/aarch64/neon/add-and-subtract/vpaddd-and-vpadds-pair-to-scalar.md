# AArch64 NEON `vpaddd` and `vpadds_f32`: adding the two lanes of a vector

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vpaddd`

```rust
/// Floating-point add pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpaddd_f64)
#[target_feature(enable = "neon")]
pub fn vpaddd_f64(a: float64x2_t) -> f64;

/// Add pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpaddd_s64)
#[target_feature(enable = "neon")]
pub fn vpaddd_s64(a: int64x2_t) -> i64;

/// Add pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpaddd_u64)
#[target_feature(enable = "neon")]
pub fn vpaddd_u64(a: uint64x2_t) -> u64;
```

## `vpadds`

```rust
/// Floating-point add pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpadds_f32)
#[target_feature(enable = "neon")]
pub fn vpadds_f32(a: float32x2_t) -> f32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L14210).
