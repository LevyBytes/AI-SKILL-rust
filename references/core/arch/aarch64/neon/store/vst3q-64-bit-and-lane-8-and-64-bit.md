# AArch64 NEON `vst3q` for `f64`, `s64`, `u64` and `p64`, and `vst3q_lane` for 8- and 64-bit lanes: three-element structures from Q registers

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vst3q`

```rust
/// Store multiple 3-element structures from three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst3q_f64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst3q_f64(a: *mut f64, b: float64x2x3_t);

/// Store multiple 3-element structures from three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst3q_s64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst3q_s64(a: *mut i64, b: int64x2x3_t);

/// Store multiple 3-element structures from three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst3q_lane_f64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst3q_lane_f64(a: *mut f64, b: float64x2x3_t, const LANE: i32);

/// Store multiple 3-element structures from three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst3q_lane_s8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst3q_lane_s8(a: *mut i8, b: int8x16x3_t, const LANE: i32);

/// Store multiple 3-element structures from three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst3q_lane_s64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst3q_lane_s64(a: *mut i64, b: int64x2x3_t, const LANE: i32);
```

```rust
/// Store multiple 3-element structures from three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst3q_lane_p64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon,aes")]
pub unsafe fn vst3q_lane_p64(a: *mut u64, b: poly64x2x3_t, const LANE: i32);

/// Store multiple 3-element structures from three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst3q_lane_u8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst3q_lane_u8(a: *mut u8, b: uint8x16x3_t, const LANE: i32);

/// Store multiple 3-element structures from three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst3q_lane_u64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst3q_lane_u64(a: *mut u64, b: uint64x2x3_t, const LANE: i32);

/// Store multiple 3-element structures from three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst3q_lane_p8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst3q_lane_p8(a: *mut u8, b: poly8x16x3_t, const LANE: i32);

/// Store multiple 3-element structures from three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst3q_p64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon,aes")]
pub unsafe fn vst3q_p64(a: *mut u64, b: poly64x2x3_t);
```

```rust
/// Store multiple 3-element structures from three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst3q_u64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst3q_u64(a: *mut u64, b: uint64x2x3_t);
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L25417).
