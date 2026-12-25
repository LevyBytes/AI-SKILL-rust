# NEON `vld1q_lane` for `f16`, `f32` and polynomials: loading one lane

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vld1q`

```rust
/// Load one single-element structure to one lane of one register
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1q_lane_f16)
/// ## Safety
///   * Neon intrinsic unsafe
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon")]
pub unsafe fn vld1q_lane_f16(
    ptr: *const f16,
    src: float16x8_t,
    const LANE: i32,
) -> float16x8_t;

/// Load one single-element structure to one lane of one register.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1q_lane_f32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1q_lane_f32(
    ptr: *const f32,
    src: float32x4_t,
    const LANE: i32,
) -> float32x4_t;

/// Load one single-element structure to one lane of one register.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1q_lane_p16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1q_lane_p16(
    ptr: *const u16,
    src: poly16x8_t,
    const LANE: i32,
) -> poly16x8_t;
```

```rust
/// Load one single-element structure to one lane of one register.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1q_lane_p8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1q_lane_p8(
    ptr: *const u8,
    src: poly8x16_t,
    const LANE: i32,
) -> poly8x16_t;

/// Load one single-element structure to one lane of one register.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1q_lane_p64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon,aes")]
pub unsafe fn vld1q_lane_p64(
    ptr: *const u64,
    src: poly64x2_t,
    const LANE: i32,
) -> poly64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L19328).
