# AArch64 NEON `vget_lane`, `vgetq_lane`, `vset_lane` and `vsetq_lane` for `f64`: reading and replacing one lane

## `vget_lane_f64`

```rust
/// Duplicate vector element to vector or scalar
#[target_feature(enable = "neon")]
pub fn vget_lane_f64(v: float64x1_t, const IMM5: i32) -> f64;
```

AArch64 NEON lane and copy intrinsics, `std::arch::aarch64`. Stable since 1.59.0.

## `vgetq_lane_f64`

```rust
/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vgetq_lane_f64)
#[target_feature(enable = "neon")]
pub fn vgetq_lane_f64(a: float64x2_t, const IMM5: i32) -> f64;
```

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vset`

```rust
/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vset_lane_f64)
#[target_feature(enable = "neon")]
pub fn vset_lane_f64(a: f64, b: float64x1_t, const LANE: i32) -> float64x1_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsetq_lane_f64)
#[target_feature(enable = "neon")]
pub fn vsetq_lane_f64(a: f64, b: float64x2_t, const LANE: i32) -> float64x2_t;
```

Source: [`neon`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/mod.rs#L343), [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs).
