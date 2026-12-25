# NEON `vminnm` and `vminnmq`: float minimum number

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vminnm`

```rust
/// Floating-point Minimum Number (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminnm_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vminnm_f16(a: float16x4_t, b: float16x4_t) -> float16x4_t;

/// Floating-point Minimum Number (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminnmq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vminnmq_f16(a: float16x8_t, b: float16x8_t) -> float16x8_t;

/// Floating-point Minimum Number (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminnm_f32)
#[target_feature(enable = "neon")]
pub fn vminnm_f32(a: float32x2_t, b: float32x2_t) -> float32x2_t;

/// Floating-point Minimum Number (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminnmq_f32)
#[target_feature(enable = "neon")]
pub fn vminnmq_f32(a: float32x4_t, b: float32x4_t) -> float32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L28627).
