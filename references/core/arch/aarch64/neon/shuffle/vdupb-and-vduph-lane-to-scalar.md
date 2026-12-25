# AArch64 NEON `vdupb_lane` and `vduph_lane`: one 8- or 16-bit lane as a scalar

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vdupb`

```rust
/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupb_lane_s8)
#[target_feature(enable = "neon")]
pub fn vdupb_lane_s8(a: int8x8_t, const N: i32) -> i8;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupb_lane_u8)
#[target_feature(enable = "neon")]
pub fn vdupb_lane_u8(a: uint8x8_t, const N: i32) -> u8;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupb_lane_p8)
#[target_feature(enable = "neon")]
pub fn vdupb_lane_p8(a: poly8x8_t, const N: i32) -> u8;

/// Extract an element from a vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupb_laneq_s8)
#[target_feature(enable = "neon")]
pub fn vdupb_laneq_s8(a: int8x16_t, const N: i32) -> i8;

/// Extract an element from a vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupb_laneq_u8)
#[target_feature(enable = "neon")]
pub fn vdupb_laneq_u8(a: uint8x16_t, const N: i32) -> u8;

/// Extract an element from a vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vdupb_laneq_p8)
#[target_feature(enable = "neon")]
pub fn vdupb_laneq_p8(a: poly8x16_t, const N: i32) -> u8;
```

## `vduph`

```rust
/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vduph_laneq_s16)
#[target_feature(enable = "neon")]
pub fn vduph_laneq_s16(a: int16x8_t, const N: i32) -> i16;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vduph_laneq_u16)
#[target_feature(enable = "neon")]
pub fn vduph_laneq_u16(a: uint16x8_t, const N: i32) -> u16;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vduph_laneq_p16)
#[target_feature(enable = "neon")]
pub fn vduph_laneq_p16(a: poly16x8_t, const N: i32) -> u16;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vduph_lane_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vduph_lane_f16(a: float16x4_t, const N: i32) -> f16;

/// Extract an element from a vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vduph_laneq_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vduph_laneq_f16(a: float16x8_t, const N: i32) -> f16;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vduph_lane_s16)
#[target_feature(enable = "neon")]
pub fn vduph_lane_s16(a: int16x4_t, const N: i32) -> i16;

/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vduph_lane_u16)
#[target_feature(enable = "neon")]
pub fn vduph_lane_u16(a: uint16x4_t, const N: i32) -> u16;
```

```rust
/// Set all vector lanes to the same value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vduph_lane_p16)
#[target_feature(enable = "neon")]
pub fn vduph_lane_p16(a: poly16x4_t, const N: i32) -> u16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L8002).
