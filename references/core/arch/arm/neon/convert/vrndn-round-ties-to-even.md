# NEON `vrndn` and `vrndnq`: rounding floats to the nearest whole number, ties to even

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vrndn`

```rust
/// Floating-point round to integral, to nearest with ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndn_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vrndn_f16(a: float16x4_t) -> float16x4_t;

/// Floating-point round to integral, to nearest with ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndnq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vrndnq_f16(a: float16x8_t) -> float16x8_t;

/// Floating-point round to integral, to nearest with ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndn_f32)
#[target_feature(enable = "neon")]
pub fn vrndn_f32(a: float32x2_t) -> float32x2_t;

/// Floating-point round to integral, to nearest with ties to even
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrndnq_f32)
#[target_feature(enable = "neon")]
pub fn vrndnq_f32(a: float32x4_t) -> float32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L51411).
