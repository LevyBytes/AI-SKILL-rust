# AArch64 NEON `vst1_f64_x2` to `x4`, `vst1_lane_f64` and their `vst1q` forms: storing doubles

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vst1`

```rust
/// Store multiple single-element structures to one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1_f64_x2)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1_f64_x2(a: *mut f64, b: float64x1x2_t);

/// Store multiple single-element structures to one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1_f64_x3)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1_f64_x3(a: *mut f64, b: float64x1x3_t);

/// Store multiple single-element structures to one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1_f64_x4)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1_f64_x4(a: *mut f64, b: float64x1x4_t);

/// Store multiple single-element structures from one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1_lane_f64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1_lane_f64(a: *mut f64, b: float64x1_t, const LANE: i32);
```

## `vst1q`

```rust
/// Store multiple single-element structures to one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_f64_x2)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1q_f64_x2(a: *mut f64, b: float64x2x2_t);

/// Store multiple single-element structures to one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_f64_x3)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1q_f64_x3(a: *mut f64, b: float64x2x3_t);

/// Store multiple single-element structures to one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_f64_x4)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1q_f64_x4(a: *mut f64, b: float64x2x4_t);

/// Store multiple single-element structures from one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_lane_f64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1q_lane_f64(a: *mut f64, b: float64x2_t, const LANE: i32);
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L24961).
