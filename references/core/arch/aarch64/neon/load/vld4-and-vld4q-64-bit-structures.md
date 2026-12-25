# AArch64 NEON `vld4_f64`, `vld4q` for `f64`, `s64`, `u64` and `p64`, and `vld4_lane` for these: four-element structures

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vld4`

```rust
/// Load multiple 4-element structures to four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld4_f64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld4_f64(a: *const f64) -> float64x1x4_t;

/// Load multiple 4-element structures to four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld4_lane_f64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld4_lane_f64(
    a: *const f64,
    b: float64x1x4_t,
    const LANE: i32,
) -> float64x1x4_t;

/// Load multiple 4-element structures to four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld4_lane_s64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld4_lane_s64(a: *const i64, b: int64x1x4_t, const LANE: i32) -> int64x1x4_t;

/// Load multiple 4-element structures to four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld4_lane_p64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon,aes")]
pub unsafe fn vld4_lane_p64(
    a: *const u64,
    b: poly64x1x4_t,
    const LANE: i32,
) -> poly64x1x4_t;
```

```rust
/// Load multiple 4-element structures to four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld4_lane_u64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld4_lane_u64(
    a: *const u64,
    b: uint64x1x4_t,
    const LANE: i32,
) -> uint64x1x4_t;
```

## `vld4q`

```rust
/// Load multiple 4-element structures to four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld4q_f64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld4q_f64(a: *const f64) -> float64x2x4_t;

/// Load multiple 4-element structures to four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld4q_s64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld4q_s64(a: *const i64) -> int64x2x4_t;

/// Load multiple 4-element structures to four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld4q_p64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon,aes")]
pub unsafe fn vld4q_p64(a: *const u64) -> poly64x2x4_t;

/// Load multiple 4-element structures to four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld4q_u64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld4q_u64(a: *const u64) -> uint64x2x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L11023).
