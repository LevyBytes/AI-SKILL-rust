# NEON `vmov_n` and `vmovq_n` for `f16`, `f32`, `p8` and `p16`: broadcast of a scalar

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmov`

```rust
/// Duplicate element to vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmov_n_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon")]
pub fn vmov_n_f16(a: f16) -> float16x4_t;

/// Duplicate element to vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmovq_n_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon")]
pub fn vmovq_n_f16(a: f16) -> float16x8_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmov_n_f32)
#[target_feature(enable = "neon")]
pub fn vmov_n_f32(value: f32) -> float32x2_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmovq_n_f32)
#[target_feature(enable = "neon")]
pub fn vmovq_n_f32(value: f32) -> float32x4_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmov_n_p16)
#[target_feature(enable = "neon")]
pub fn vmov_n_p16(value: u16) -> poly16x4_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmov_n_p8)
#[target_feature(enable = "neon")]
pub fn vmov_n_p8(value: u8) -> poly8x8_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmovq_n_p16)
#[target_feature(enable = "neon")]
pub fn vmovq_n_p16(value: u16) -> poly16x8_t;
```

```rust
/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmovq_n_p8)
#[target_feature(enable = "neon")]
pub fn vmovq_n_p8(value: u8) -> poly8x16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L31545).
