# AArch64 NEON `vdup_lane`, `vdup_laneq` and their `q` forms for `f64` and `p64`: broadcast of a lane

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vdup`

```rust
/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_lane_f64)
#[target_feature(enable = "neon")]
pub fn vdup_lane_f64(a: float64x1_t, const N: i32) -> float64x1_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_lane_p64)
#[target_feature(enable = "neon")]
pub fn vdup_lane_p64(a: poly64x1_t, const N: i32) -> poly64x1_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_laneq_f64)
#[target_feature(enable = "neon")]
pub fn vdup_laneq_f64(a: float64x2_t, const N: i32) -> float64x1_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_laneq_p64)
#[target_feature(enable = "neon")]
pub fn vdup_laneq_p64(a: poly64x2_t, const N: i32) -> poly64x1_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_lane_f64)
#[target_feature(enable = "neon")]
pub fn vdupq_lane_f64(a: float64x1_t, const N: i32) -> float64x2_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_lane_p64)
#[target_feature(enable = "neon")]
pub fn vdupq_lane_p64(a: poly64x1_t, const N: i32) -> poly64x2_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_laneq_f64)
#[target_feature(enable = "neon")]
pub fn vdupq_laneq_f64(a: float64x2_t, const N: i32) -> float64x2_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_laneq_p64)
#[target_feature(enable = "neon")]
pub fn vdupq_laneq_p64(a: poly64x2_t, const N: i32) -> poly64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L7958).
