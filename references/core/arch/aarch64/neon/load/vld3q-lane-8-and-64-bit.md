# AArch64 NEON `vld3q_lane` for 8- and 64-bit lanes: one structure into one lane

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vld3q`

```rust
/// Load multiple 3-element structures to three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld3q_lane_f64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld3q_lane_f64(
    a: *const f64,
    b: float64x2x3_t,
    const LANE: i32,
) -> float64x2x3_t;

/// Load multiple 3-element structures to three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld3q_lane_p64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon,aes")]
pub unsafe fn vld3q_lane_p64(
    a: *const u64,
    b: poly64x2x3_t,
    const LANE: i32,
) -> poly64x2x3_t;

/// Load multiple 3-element structures to two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld3q_lane_s8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld3q_lane_s8(a: *const i8, b: int8x16x3_t, const LANE: i32) -> int8x16x3_t;

/// Load multiple 3-element structures to two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld3q_lane_s64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld3q_lane_s64(
    a: *const i64,
    b: int64x2x3_t,
    const LANE: i32,
) -> int64x2x3_t;
```

```rust
/// Load multiple 3-element structures to three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld3q_lane_u8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld3q_lane_u8(
    a: *const u8,
    b: uint8x16x3_t,
    const LANE: i32,
) -> uint8x16x3_t;

/// Load multiple 3-element structures to three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld3q_lane_u64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld3q_lane_u64(
    a: *const u64,
    b: uint64x2x3_t,
    const LANE: i32,
) -> uint64x2x3_t;

/// Load multiple 3-element structures to three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld3q_lane_p8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld3q_lane_p8(
    a: *const u8,
    b: poly8x16x3_t,
    const LANE: i32,
) -> poly8x16x3_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L10818).
