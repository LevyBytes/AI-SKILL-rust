# NEON `vdup_n`, `vdup_lane` and `vdup_laneq` for `p8` and `p16`: broadcast

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vdup`

```rust
/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_lane_p16)
#[target_feature(enable = "neon")]
pub fn vdup_lane_p16(a: poly16x4_t, const N: i32) -> poly16x4_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_lane_p16)
#[target_feature(enable = "neon")]
pub fn vdupq_lane_p16(a: poly16x4_t, const N: i32) -> poly16x8_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_lane_p8)
#[target_feature(enable = "neon")]
pub fn vdup_lane_p8(a: poly8x8_t, const N: i32) -> poly8x8_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_lane_p8)
#[target_feature(enable = "neon")]
pub fn vdupq_lane_p8(a: poly8x8_t, const N: i32) -> poly8x16_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_laneq_p16)
#[target_feature(enable = "neon")]
pub fn vdup_laneq_p16(a: poly16x8_t, const N: i32) -> poly16x4_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_laneq_p16)
#[target_feature(enable = "neon")]
pub fn vdupq_laneq_p16(a: poly16x8_t, const N: i32) -> poly16x8_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_laneq_p8)
#[target_feature(enable = "neon")]
pub fn vdup_laneq_p8(a: poly8x16_t, const N: i32) -> poly8x8_t;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_laneq_p8)
#[target_feature(enable = "neon")]
pub fn vdupq_laneq_p8(a: poly8x16_t, const N: i32) -> poly8x16_t;
```

```rust
/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_n_p16)
#[target_feature(enable = "neon")]
pub fn vdup_n_p16(value: u16) -> poly16x4_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdup_n_p8)
#[target_feature(enable = "neon")]
pub fn vdup_n_p8(value: u8) -> poly8x8_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_n_p16)
#[target_feature(enable = "neon")]
pub fn vdupq_n_p16(value: u16) -> poly16x8_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupq_n_p8)
#[target_feature(enable = "neon")]
pub fn vdupq_n_p8(value: u8) -> poly8x16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L10499).
