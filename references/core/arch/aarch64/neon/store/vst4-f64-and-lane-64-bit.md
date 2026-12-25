# AArch64 NEON `vst4_f64` and `vst4_lane` for `f64`, `s64`, `u64` and `p64`: four-element structures from D registers

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vst4`

```rust
/// Store multiple 4-element structures from four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst4_f64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst4_f64(a: *mut f64, b: float64x1x4_t);

/// Store multiple 4-element structures from four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst4_lane_f64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst4_lane_f64(a: *mut f64, b: float64x1x4_t, const LANE: i32);

/// Store multiple 4-element structures from four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst4_lane_s64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst4_lane_s64(a: *mut i64, b: int64x1x4_t, const LANE: i32);

/// Store multiple 4-element structures from four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst4_lane_p64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon,aes")]
pub unsafe fn vst4_lane_p64(a: *mut u64, b: poly64x1x4_t, const LANE: i32);

/// Store multiple 4-element structures from four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst4_lane_u64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst4_lane_u64(a: *mut u64, b: uint64x1x4_t, const LANE: i32);
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L25573).
