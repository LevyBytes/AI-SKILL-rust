# AArch64 NEON `vfmlsl_high_f16`, `vfmlsl_lane_high_f16` and their `q` and `laneq` forms: widening fused multiply-subtract

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vfmlsl_high`

```rust
/// Floating-point fused Multiply-Subtract Long from accumulator (vector).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmlsl_high_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16,fhm")]
pub fn vfmlsl_high_f16(r: float32x2_t, a: float16x4_t, b: float16x4_t) -> float32x2_t;

/// Floating-point fused Multiply-Subtract Long from accumulator (vector).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmlslq_high_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16,fhm")]
pub fn vfmlslq_high_f16(r: float32x4_t, a: float16x8_t, b: float16x8_t) -> float32x4_t;
```

## `vfmlsl_lane_high`

```rust
/// Floating-point fused Multiply-Subtract Long from accumulator (by element).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmlsl_lane_high_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16,fhm")]
pub fn vfmlsl_lane_high_f16(
    r: float32x2_t,
    a: float16x4_t,
    b: float16x4_t,
    const LANE: i32,
) -> float32x2_t;

/// Floating-point fused Multiply-Subtract Long from accumulator (by element).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmlsl_laneq_high_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16,fhm")]
pub fn vfmlsl_laneq_high_f16(
    r: float32x2_t,
    a: float16x4_t,
    b: float16x8_t,
    const LANE: i32,
) -> float32x2_t;

/// Floating-point fused Multiply-Subtract Long from accumulator (by element).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmlslq_lane_high_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16,fhm")]
pub fn vfmlslq_lane_high_f16(
    r: float32x4_t,
    a: float16x8_t,
    b: float16x4_t,
    const LANE: i32,
) -> float32x4_t;
```

```rust
/// Floating-point fused Multiply-Subtract Long from accumulator (by element).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmlslq_laneq_high_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16,fhm")]
pub fn vfmlslq_laneq_high_f16(
    r: float32x4_t,
    a: float16x8_t,
    b: float16x8_t,
    const LANE: i32,
) -> float32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L9224).
