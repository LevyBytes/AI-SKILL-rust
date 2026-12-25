# NEON `vld1q_lane` for unsigned integers: loading one lane

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vld1q`

```rust
/// Load one single-element structure to one lane of one register.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1q_lane_u16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1q_lane_u16(
    ptr: *const u16,
    src: uint16x8_t,
    const LANE: i32,
) -> uint16x8_t;

/// Load one single-element structure to one lane of one register.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1q_lane_u32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1q_lane_u32(
    ptr: *const u32,
    src: uint32x4_t,
    const LANE: i32,
) -> uint32x4_t;

/// Load one single-element structure to one lane of one register.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1q_lane_u64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1q_lane_u64(
    ptr: *const u64,
    src: uint64x2_t,
    const LANE: i32,
) -> uint64x2_t;
```

```rust
/// Load one single-element structure to one lane of one register.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1q_lane_u8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1q_lane_u8(
    ptr: *const u8,
    src: uint8x16_t,
    const LANE: i32,
) -> uint8x16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L19803).
