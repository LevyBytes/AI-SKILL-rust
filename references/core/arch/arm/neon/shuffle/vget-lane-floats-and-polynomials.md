# NEON `vget_lane` and `vgetq_lane` for `f16`, `f32` and polynomials: reading one lane

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vget`

```rust
/// Duplicate vector element to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vget_lane_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon")]
pub fn vget_lane_f16(a: float16x4_t, const LANE: i32) -> f16;

/// Duplicate vector element to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vgetq_lane_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon")]
pub fn vgetq_lane_f16(a: float16x8_t, const LANE: i32) -> f16;

/// Move vector element to general-purpose register
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vget_lane_f32)
#[target_feature(enable = "neon")]
pub fn vget_lane_f32(v: float32x2_t, const IMM5: i32) -> f32;

/// Move vector element to general-purpose register
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vgetq_lane_f32)
#[target_feature(enable = "neon")]
pub fn vgetq_lane_f32(v: float32x4_t, const IMM5: i32) -> f32;

/// Move vector element to general-purpose register
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vget_lane_p16)
#[target_feature(enable = "neon")]
pub fn vget_lane_p16(v: poly16x4_t, const IMM5: i32) -> u16;

/// Move vector element to general-purpose register
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vget_lane_p8)
#[target_feature(enable = "neon")]
pub fn vget_lane_p8(v: poly8x8_t, const IMM5: i32) -> u8;

/// Move vector element to general-purpose register
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vgetq_lane_p16)
#[target_feature(enable = "neon")]
pub fn vgetq_lane_p16(v: poly16x8_t, const IMM5: i32) -> u16;
```

```rust
/// Move vector element to general-purpose register
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vgetq_lane_p64)
#[target_feature(enable = "neon")]
pub fn vgetq_lane_p64(v: poly64x2_t, const IMM5: i32) -> u64;

/// Move vector element to general-purpose register
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vgetq_lane_p8)
#[target_feature(enable = "neon")]
pub fn vgetq_lane_p8(v: poly8x16_t, const IMM5: i32) -> u8;

/// Move vector element to general-purpose register
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vget_lane_p64)
#[target_feature(enable = "neon")]
pub fn vget_lane_p64(v: poly64x1_t, const IMM5: i32) -> u64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L16017).
