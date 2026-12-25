# AArch64 NEON `vcmla_lane_f32` and `vcmla_laneq_f32` with their `q` forms: complex multiply-accumulate by a lane without rotation

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcmla`

```rust
/// Floating-point complex multiply accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcmla_lane_f32)
// Nightly-only: `stdarch_neon_fcma`
#[target_feature(enable = "neon,fcma")]
pub fn vcmla_lane_f32(
    a: float32x2_t,
    b: float32x2_t,
    c: float32x2_t,
    const LANE: i32,
) -> float32x2_t;

/// Floating-point complex multiply accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcmlaq_lane_f32)
// Nightly-only: `stdarch_neon_fcma`
#[target_feature(enable = "neon,fcma")]
pub fn vcmlaq_lane_f32(
    a: float32x4_t,
    b: float32x4_t,
    c: float32x2_t,
    const LANE: i32,
) -> float32x4_t;

/// Floating-point complex multiply accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcmla_laneq_f32)
// Nightly-only: `stdarch_neon_fcma`
#[target_feature(enable = "neon,fcma")]
pub fn vcmla_laneq_f32(
    a: float32x2_t,
    b: float32x2_t,
    c: float32x4_t,
    const LANE: i32,
) -> float32x2_t;
```

```rust
/// Floating-point complex multiply accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcmlaq_laneq_f32)
// Nightly-only: `stdarch_neon_fcma`
#[target_feature(enable = "neon,fcma")]
pub fn vcmlaq_laneq_f32(
    a: float32x4_t,
    b: float32x4_t,
    c: float32x4_t,
    const LANE: i32,
) -> float32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L3398).
