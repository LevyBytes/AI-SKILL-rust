# NEON `vmla`, `vmla_n` and `vmla_lane` for `f32`: multiply-accumulate

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmla`

```rust
/// Floating-point multiply-add to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmla_f32)
#[target_feature(enable = "neon")]
pub fn vmla_f32(a: float32x2_t, b: float32x2_t, c: float32x2_t) -> float32x2_t;

/// Floating-point multiply-add to accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlaq_f32)
#[target_feature(enable = "neon")]
pub fn vmlaq_f32(a: float32x4_t, b: float32x4_t, c: float32x4_t) -> float32x4_t;

/// Vector multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmla_lane_f32)
#[target_feature(enable = "neon")]
pub fn vmla_lane_f32(
    a: float32x2_t,
    b: float32x2_t,
    c: float32x2_t,
    const LANE: i32,
) -> float32x2_t;

/// Vector multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmla_laneq_f32)
#[target_feature(enable = "neon")]
pub fn vmla_laneq_f32(
    a: float32x2_t,
    b: float32x2_t,
    c: float32x4_t,
    const LANE: i32,
) -> float32x2_t;

/// Vector multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlaq_lane_f32)
#[target_feature(enable = "neon")]
pub fn vmlaq_lane_f32(
    a: float32x4_t,
    b: float32x4_t,
    c: float32x2_t,
    const LANE: i32,
) -> float32x4_t;
```

```rust
/// Vector multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlaq_laneq_f32)
#[target_feature(enable = "neon")]
pub fn vmlaq_laneq_f32(
    a: float32x4_t,
    b: float32x4_t,
    c: float32x4_t,
    const LANE: i32,
) -> float32x4_t;

/// Vector multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmla_n_f32)
#[target_feature(enable = "neon")]
pub fn vmla_n_f32(a: float32x2_t, b: float32x2_t, c: f32) -> float32x2_t;

/// Vector multiply accumulate with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlaq_n_f32)
#[target_feature(enable = "neon")]
pub fn vmlaq_n_f32(a: float32x4_t, b: float32x4_t, c: f32) -> float32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L28744).
