# NEON `vld3_lane_p8` and `vld3_lane_p16`: one structure into one lane

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vld3`

```rust
/// Load multiple 3-element structures to three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld3_lane_p8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld3_lane_p8(a: *const u8, b: poly8x8x3_t, const LANE: i32) -> poly8x8x3_t;

/// Load multiple 3-element structures to three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld3_lane_p16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld3_lane_p16(
    a: *const u16,
    b: poly16x4x3_t,
    const LANE: i32,
) -> poly16x4x3_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L25305).
