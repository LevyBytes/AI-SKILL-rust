# AArch64 NEON `vext` and `vextq` for `f64` and `p64`: extracting from a pair of vectors

## `vext_p64` and `vext_f64`

```rust
/// Extract vector from pair of vectors
#[target_feature(enable = "neon")]
pub fn vext_p64(a: poly64x1_t, _b: poly64x1_t, const N: i32) -> poly64x1_t;

/// Extract vector from pair of vectors
#[target_feature(enable = "neon")]
pub fn vext_f64(a: float64x1_t, _b: float64x1_t, const N: i32) -> float64x1_t;
```

AArch64 NEON lane and copy intrinsics, `std::arch::aarch64`. Stable since 1.59.0.

## `vextq_f64` and `vextq_p64`

```rust
/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vextq_f64)
#[target_feature(enable = "neon")]
pub fn vextq_f64(a: float64x2_t, b: float64x2_t, const N: i32) -> float64x2_t;

/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vextq_p64)
#[target_feature(enable = "neon")]
pub fn vextq_p64(a: poly64x2_t, b: poly64x2_t, const N: i32) -> poly64x2_t;
```

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

Source: [`neon`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/mod.rs#L246), [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs).
