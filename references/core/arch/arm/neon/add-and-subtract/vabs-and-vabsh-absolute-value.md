# NEON `vabs`, `vabsq` and `vabsh_f16`: absolute value

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vabs`

```rust
/// Floating-point absolute value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabs_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vabs_f16(a: float16x4_t) -> float16x4_t;

/// Floating-point absolute value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabsq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vabsq_f16(a: float16x8_t) -> float16x8_t;

/// Floating-point absolute value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabs_f32)
#[target_feature(enable = "neon")]
pub fn vabs_f32(a: float32x2_t) -> float32x2_t;

/// Floating-point absolute value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabsq_f32)
#[target_feature(enable = "neon")]
pub fn vabsq_f32(a: float32x4_t) -> float32x4_t;

/// Absolute value (wrapping).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabs_s8)
#[target_feature(enable = "neon")]
pub fn vabs_s8(a: int8x8_t) -> int8x8_t;

/// Absolute value (wrapping).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabsq_s8)
#[target_feature(enable = "neon")]
pub fn vabsq_s8(a: int8x16_t) -> int8x16_t;

/// Absolute value (wrapping).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabs_s16)
#[target_feature(enable = "neon")]
pub fn vabs_s16(a: int16x4_t) -> int16x4_t;
```

```rust
/// Absolute value (wrapping).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabsq_s16)
#[target_feature(enable = "neon")]
pub fn vabsq_s16(a: int16x8_t) -> int16x8_t;

/// Absolute value (wrapping).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabs_s32)
#[target_feature(enable = "neon")]
pub fn vabs_s32(a: int32x2_t) -> int32x2_t;

/// Absolute value (wrapping).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabsq_s32)
#[target_feature(enable = "neon")]
pub fn vabsq_s32(a: int32x4_t) -> int32x4_t;
```

## `vabsh`

```rust
/// Floating-point absolute value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabsh_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vabsh_f16(a: f16) -> f16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L1432).
