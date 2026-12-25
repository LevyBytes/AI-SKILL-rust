# AArch64 NEON `vfma_lane` and `vfma_laneq` for `f16`: fused multiply-add by a lane

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vfma`

```rust
/// Floating-point fused multiply-add to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfma_lane_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vfma_lane_f16(
    a: float16x4_t,
    b: float16x4_t,
    c: float16x4_t,
    const LANE: i32,
) -> float16x4_t;

/// Floating-point fused multiply-add to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfma_laneq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vfma_laneq_f16(
    a: float16x4_t,
    b: float16x4_t,
    c: float16x8_t,
    const LANE: i32,
) -> float16x4_t;

/// Floating-point fused multiply-add to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmaq_lane_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vfmaq_lane_f16(
    a: float16x8_t,
    b: float16x8_t,
    c: float16x4_t,
    const LANE: i32,
) -> float16x8_t;
```

```rust
/// Floating-point fused multiply-add to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmaq_laneq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vfmaq_laneq_f16(
    a: float16x8_t,
    b: float16x8_t,
    c: float16x8_t,
    const LANE: i32,
) -> float16x8_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L8596).
