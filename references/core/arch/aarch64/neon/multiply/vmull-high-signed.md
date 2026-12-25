# AArch64 NEON `vmull_high`, `vmull_high_n` and `vmull_high_lane` for signed integers: widening multiply of upper halves

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmull_high`

```rust
/// Multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_high_lane_s16)
#[target_feature(enable = "neon")]
pub fn vmull_high_lane_s16(a: int16x8_t, b: int16x4_t, const LANE: i32) -> int32x4_t;

/// Multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_high_laneq_s16)
#[target_feature(enable = "neon")]
pub fn vmull_high_laneq_s16(a: int16x8_t, b: int16x8_t, const LANE: i32) -> int32x4_t;

/// Multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_high_lane_s32)
#[target_feature(enable = "neon")]
pub fn vmull_high_lane_s32(a: int32x4_t, b: int32x2_t, const LANE: i32) -> int64x2_t;

/// Multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_high_laneq_s32)
#[target_feature(enable = "neon")]
pub fn vmull_high_laneq_s32(a: int32x4_t, b: int32x4_t, const LANE: i32) -> int64x2_t;

/// Multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_high_n_s16)
#[target_feature(enable = "neon")]
pub fn vmull_high_n_s16(a: int16x8_t, b: i16) -> int32x4_t;

/// Multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_high_n_s32)
#[target_feature(enable = "neon")]
pub fn vmull_high_n_s32(a: int32x4_t, b: i32) -> int64x2_t;

/// Signed multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_high_s8)
#[target_feature(enable = "neon")]
pub fn vmull_high_s8(a: int8x16_t, b: int8x16_t) -> int16x8_t;

/// Signed multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_high_s16)
#[target_feature(enable = "neon")]
pub fn vmull_high_s16(a: int16x8_t, b: int16x8_t) -> int32x4_t;
```

```rust
/// Signed multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_high_s32)
#[target_feature(enable = "neon")]
pub fn vmull_high_s32(a: int32x4_t, b: int32x4_t) -> int64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L13501).
