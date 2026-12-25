# NEON `vcage` and `vcagt`: comparing magnitudes, greater

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcage`

```rust
/// Floating-point absolute compare greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcage_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcage_f16(a: float16x4_t, b: float16x4_t) -> uint16x4_t;

/// Floating-point absolute compare greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcageq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcageq_f16(a: float16x8_t, b: float16x8_t) -> uint16x8_t;

/// Floating-point absolute compare greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcage_f32)
#[target_feature(enable = "neon")]
pub fn vcage_f32(a: float32x2_t, b: float32x2_t) -> uint32x2_t;

/// Floating-point absolute compare greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcageq_f32)
#[target_feature(enable = "neon")]
pub fn vcageq_f32(a: float32x4_t, b: float32x4_t) -> uint32x4_t;
```

## `vcagt`

```rust
/// Floating-point absolute compare greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcagt_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcagt_f16(a: float16x4_t, b: float16x4_t) -> uint16x4_t;

/// Floating-point absolute compare greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcagtq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcagtq_f16(a: float16x8_t, b: float16x8_t) -> uint16x8_t;

/// Floating-point absolute compare greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcagt_f32)
#[target_feature(enable = "neon")]
pub fn vcagt_f32(a: float32x2_t, b: float32x2_t) -> uint32x2_t;

/// Floating-point absolute compare greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcagtq_f32)
#[target_feature(enable = "neon")]
pub fn vcagtq_f32(a: float32x4_t, b: float32x4_t) -> uint32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L4777).
