# NEON `vld1q_lane` for signed integers: loading one lane

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vld1q`

```rust
/// Load one single-element structure to one lane of one register.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1q_lane_s16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1q_lane_s16(
    ptr: *const i16,
    src: int16x8_t,
    const LANE: i32,
) -> int16x8_t;

/// Load one single-element structure to one lane of one register.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1q_lane_s32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1q_lane_s32(
    ptr: *const i32,
    src: int32x4_t,
    const LANE: i32,
) -> int32x4_t;

/// Load one single-element structure to one lane of one register.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1q_lane_s64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1q_lane_s64(
    ptr: *const i64,
    src: int64x2_t,
    const LANE: i32,
) -> int64x2_t;

/// Load one single-element structure to one lane of one register.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1q_lane_s8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1q_lane_s8(ptr: *const i8, src: int8x16_t, const LANE: i32) -> int8x16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L19703).
