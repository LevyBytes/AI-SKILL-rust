# NEON `vset_lane` and `vsetq_lane` for floats and signed integers: replacing one lane

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vset`

```rust
/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vset_lane_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vset_lane_f16(a: f16, b: float16x4_t, const LANE: i32) -> float16x4_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsetq_lane_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vsetq_lane_f16(a: f16, b: float16x8_t, const LANE: i32) -> float16x8_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vset_lane_f32)
#[target_feature(enable = "neon")]
pub fn vset_lane_f32(a: f32, b: float32x2_t, const LANE: i32) -> float32x2_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsetq_lane_f32)
#[target_feature(enable = "neon")]
pub fn vsetq_lane_f32(a: f32, b: float32x4_t, const LANE: i32) -> float32x4_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vset_lane_s8)
#[target_feature(enable = "neon")]
pub fn vset_lane_s8(a: i8, b: int8x8_t, const LANE: i32) -> int8x8_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsetq_lane_s8)
#[target_feature(enable = "neon")]
pub fn vsetq_lane_s8(a: i8, b: int8x16_t, const LANE: i32) -> int8x16_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vset_lane_s16)
#[target_feature(enable = "neon")]
pub fn vset_lane_s16(a: i16, b: int16x4_t, const LANE: i32) -> int16x4_t;
```

```rust
/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsetq_lane_s16)
#[target_feature(enable = "neon")]
pub fn vsetq_lane_s16(a: i16, b: int16x8_t, const LANE: i32) -> int16x8_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vset_lane_s32)
#[target_feature(enable = "neon")]
pub fn vset_lane_s32(a: i32, b: int32x2_t, const LANE: i32) -> int32x2_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsetq_lane_s32)
#[target_feature(enable = "neon")]
pub fn vsetq_lane_s32(a: i32, b: int32x4_t, const LANE: i32) -> int32x4_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsetq_lane_s64)
#[target_feature(enable = "neon")]
pub fn vsetq_lane_s64(a: i64, b: int64x2_t, const LANE: i32) -> int64x2_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vset_lane_s64)
#[target_feature(enable = "neon")]
pub fn vset_lane_s64(a: i64, b: int64x1_t, const LANE: i32) -> int64x1_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L53338).
