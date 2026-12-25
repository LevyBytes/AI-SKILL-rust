# AArch64 NEON `vfmlal_high_f16`, `vfmlal_lane_high_f16` and their `q` and `laneq` forms: widening fused multiply-add

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vfmlal_high`

```rust
/// Floating-point fused Multiply-Add Long to accumulator (vector).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmlal_high_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16,fhm")]
pub fn vfmlal_high_f16(r: float32x2_t, a: float16x4_t, b: float16x4_t) -> float32x2_t;

/// Floating-point fused Multiply-Add Long to accumulator (vector).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmlalq_high_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16,fhm")]
pub fn vfmlalq_high_f16(r: float32x4_t, a: float16x8_t, b: float16x8_t) -> float32x4_t;
```

## `vfmlal_lane_high`

```rust
/// Floating-point fused Multiply-Add Long to accumulator (by element).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmlal_lane_high_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16,fhm")]
pub fn vfmlal_lane_high_f16(
    r: float32x2_t,
    a: float16x4_t,
    b: float16x4_t,
    const LANE: i32,
) -> float32x2_t;

/// Floating-point fused Multiply-Add Long to accumulator (by element).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmlal_laneq_high_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16,fhm")]
pub fn vfmlal_laneq_high_f16(
    r: float32x2_t,
    a: float16x4_t,
    b: float16x8_t,
    const LANE: i32,
) -> float32x2_t;

/// Floating-point fused Multiply-Add Long to accumulator (by element).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmlalq_lane_high_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16,fhm")]
pub fn vfmlalq_lane_high_f16(
    r: float32x4_t,
    a: float16x8_t,
    b: float16x4_t,
    const LANE: i32,
) -> float32x4_t;
```

```rust
/// Floating-point fused Multiply-Add Long to accumulator (by element).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vfmlalq_laneq_high_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16,fhm")]
pub fn vfmlalq_laneq_high_f16(
    r: float32x4_t,
    a: float16x8_t,
    b: float16x8_t,
    const LANE: i32,
) -> float32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L8912).
