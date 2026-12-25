# NEON `vmull`, `vmull_n` and `vmull_lane` for signed integers: widening multiply

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmull`

```rust
/// Vector long multiply by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_lane_s16)
#[target_feature(enable = "neon")]
pub fn vmull_lane_s16(a: int16x4_t, b: int16x4_t, const LANE: i32) -> int32x4_t;

/// Vector long multiply by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_laneq_s16)
#[target_feature(enable = "neon")]
pub fn vmull_laneq_s16(a: int16x4_t, b: int16x8_t, const LANE: i32) -> int32x4_t;

/// Vector long multiply by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_lane_s32)
#[target_feature(enable = "neon")]
pub fn vmull_lane_s32(a: int32x2_t, b: int32x2_t, const LANE: i32) -> int64x2_t;

/// Vector long multiply by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_laneq_s32)
#[target_feature(enable = "neon")]
pub fn vmull_laneq_s32(a: int32x2_t, b: int32x4_t, const LANE: i32) -> int64x2_t;

/// Vector long multiply with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_n_s16)
#[target_feature(enable = "neon")]
pub fn vmull_n_s16(a: int16x4_t, b: i16) -> int32x4_t;

/// Vector long multiply with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_n_s32)
#[target_feature(enable = "neon")]
pub fn vmull_n_s32(a: int32x2_t, b: i32) -> int64x2_t;

/// Signed multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_s16)
#[target_feature(enable = "neon")]
pub fn vmull_s16(a: int16x4_t, b: int16x4_t) -> int32x4_t;

/// Signed multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_s32)
#[target_feature(enable = "neon")]
pub fn vmull_s32(a: int32x2_t, b: int32x2_t) -> int64x2_t;
```

```rust
/// Signed multiply long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmull_s8)
#[target_feature(enable = "neon")]
pub fn vmull_s8(a: int8x8_t, b: int8x8_t) -> int16x8_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L33441).
