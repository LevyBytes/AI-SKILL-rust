# NEON `vld1_lane` for signed and unsigned integers: loading one lane

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vld1`

```rust
/// Load one single-element structure to one lane of one register.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1_lane_s16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1_lane_s16(ptr: *const i16, src: int16x4_t, const LANE: i32) -> int16x4_t;

/// Load one single-element structure to one lane of one register.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1_lane_s32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1_lane_s32(ptr: *const i32, src: int32x2_t, const LANE: i32) -> int32x2_t;

/// Load one single-element structure to one lane of one register.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1_lane_s64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1_lane_s64(ptr: *const i64, src: int64x1_t, const LANE: i32) -> int64x1_t;

/// Load one single-element structure to one lane of one register.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1_lane_s8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1_lane_s8(ptr: *const i8, src: int8x8_t, const LANE: i32) -> int8x8_t;

/// Load one single-element structure to one lane of one register.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1_lane_u16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1_lane_u16(
    ptr: *const u16,
    src: uint16x4_t,
    const LANE: i32,
) -> uint16x4_t;
```

```rust
/// Load one single-element structure to one lane of one register.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1_lane_u32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1_lane_u32(
    ptr: *const u32,
    src: uint32x2_t,
    const LANE: i32,
) -> uint32x2_t;

/// Load one single-element structure to one lane of one register.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1_lane_u64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1_lane_u64(
    ptr: *const u64,
    src: uint64x1_t,
    const LANE: i32,
) -> uint64x1_t;

/// Load one single-element structure to one lane of one register.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1_lane_u8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1_lane_u8(ptr: *const u8, src: uint8x8_t, const LANE: i32) -> uint8x8_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L19428).
