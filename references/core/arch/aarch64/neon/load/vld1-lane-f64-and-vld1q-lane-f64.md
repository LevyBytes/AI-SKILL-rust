# AArch64 NEON `vld1_lane_f64` and `vld1q_lane_f64`: loading one lane

AArch64 NEON lane and copy intrinsics, `std::arch::aarch64`. Stable since 1.59.0.

## `vld1`

```rust
/// Load one single-element structure to one lane of one register.
#[target_feature(enable = "neon")]
pub unsafe fn vld1_lane_f64(
    ptr: *const f64,
    src: float64x1_t,
    const LANE: i32,
) -> float64x1_t;
```

## `vld1q`

```rust
/// Load one single-element structure to one lane of one register.
#[target_feature(enable = "neon")]
pub unsafe fn vld1q_lane_f64(
    ptr: *const f64,
    src: float64x2_t,
    const LANE: i32,
) -> float64x2_t;
```

Source: [`neon`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/mod.rs#L121).
