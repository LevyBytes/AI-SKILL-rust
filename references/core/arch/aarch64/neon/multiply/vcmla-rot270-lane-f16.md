# AArch64 NEON `vcmla_rot270_lane_f16` and `vcmla_rot270_laneq_f16` with their `q` forms: complex multiply-accumulate by a lane, rotated by 270 degrees

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcmla_rot270`

```rust
/// Floating-point complex multiply accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcmla_rot270_lane_f16)
// Nightly-only: `stdarch_neon_fcma`
#[target_feature(enable = "neon,fcma,neon,fp16")]
pub fn vcmla_rot270_lane_f16(
    a: float16x4_t,
    b: float16x4_t,
    c: float16x4_t,
    const LANE: i32,
) -> float16x4_t;

/// Floating-point complex multiply accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcmlaq_rot270_lane_f16)
// Nightly-only: `stdarch_neon_fcma`
#[target_feature(enable = "neon,fcma,neon,fp16")]
pub fn vcmlaq_rot270_lane_f16(
    a: float16x8_t,
    b: float16x8_t,
    c: float16x4_t,
    const LANE: i32,
) -> float16x8_t;

/// Floating-point complex multiply accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcmla_rot270_laneq_f16)
// Nightly-only: `stdarch_neon_fcma`
#[target_feature(enable = "neon,fcma,neon,fp16")]
pub fn vcmla_rot270_laneq_f16(
    a: float16x4_t,
    b: float16x4_t,
    c: float16x8_t,
    const LANE: i32,
) -> float16x4_t;
```

```rust
/// Floating-point complex multiply accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcmlaq_rot270_laneq_f16)
// Nightly-only: `stdarch_neon_fcma`
#[target_feature(enable = "neon,fcma,neon,fp16")]
pub fn vcmlaq_rot270_laneq_f16(
    a: float16x8_t,
    b: float16x8_t,
    c: float16x8_t,
    const LANE: i32,
) -> float16x8_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L4080).
