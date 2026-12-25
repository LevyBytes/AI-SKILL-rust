# NEON `vcale` and `vcalt`: comparing magnitudes, less

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcale`

```rust
/// Floating-point absolute compare less than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcale_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcale_f16(a: float16x4_t, b: float16x4_t) -> uint16x4_t;

/// Floating-point absolute compare less than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcaleq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcaleq_f16(a: float16x8_t, b: float16x8_t) -> uint16x8_t;

/// Floating-point absolute compare less than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcale_f32)
#[target_feature(enable = "neon")]
pub fn vcale_f32(a: float32x2_t, b: float32x2_t) -> uint32x2_t;

/// Floating-point absolute compare less than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcaleq_f32)
#[target_feature(enable = "neon")]
pub fn vcaleq_f32(a: float32x4_t, b: float32x4_t) -> uint32x4_t;
```

## `vcalt`

```rust
/// Floating-point absolute compare less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcalt_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcalt_f16(a: float16x4_t, b: float16x4_t) -> uint16x4_t;

/// Floating-point absolute compare less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcaltq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcaltq_f16(a: float16x8_t, b: float16x8_t) -> uint16x8_t;

/// Floating-point absolute compare less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcalt_f32)
#[target_feature(enable = "neon")]
pub fn vcalt_f32(a: float32x2_t, b: float32x2_t) -> uint32x2_t;

/// Floating-point absolute compare less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcaltq_f32)
#[target_feature(enable = "neon")]
pub fn vcaltq_f32(a: float32x4_t, b: float32x4_t) -> uint32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L5013).
