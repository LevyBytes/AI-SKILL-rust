# AArch64 NEON `vld2_f64`, `vld2q` for `f64`, `s64`, `u64` and `p64`, and `vld2_lane` for these: two-element structures

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vld2`

```rust
/// Load multiple 2-element structures to two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld2_f64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld2_f64(a: *const f64) -> float64x1x2_t;

/// Load multiple 2-element structures to two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld2_lane_f64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld2_lane_f64(
    a: *const f64,
    b: float64x1x2_t,
    const LANE: i32,
) -> float64x1x2_t;

/// Load multiple 2-element structures to two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld2_lane_s64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld2_lane_s64(a: *const i64, b: int64x1x2_t, const LANE: i32) -> int64x1x2_t;

/// Load multiple 2-element structures to two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld2_lane_p64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon,aes")]
pub unsafe fn vld2_lane_p64(
    a: *const u64,
    b: poly64x1x2_t,
    const LANE: i32,
) -> poly64x1x2_t;
```

```rust
/// Load multiple 2-element structures to two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld2_lane_u64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld2_lane_u64(
    a: *const u64,
    b: uint64x1x2_t,
    const LANE: i32,
) -> uint64x1x2_t;
```

## `vld2q`

```rust
/// Load multiple 2-element structures to two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld2q_f64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld2q_f64(a: *const f64) -> float64x2x2_t;

/// Load multiple 2-element structures to two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld2q_s64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld2q_s64(a: *const i64) -> int64x2x2_t;

/// Load multiple 2-element structures to two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld2q_p64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon,aes")]
pub unsafe fn vld2q_p64(a: *const u64) -> poly64x2x2_t;

/// Load multiple 2-element structures to two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld2q_u64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld2q_u64(a: *const u64) -> uint64x2x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L10360).
