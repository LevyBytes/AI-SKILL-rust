# NEON `vcvt_u16_f16`, `vcvt_u32_f32`, `vcvt_n_u16_f16` and `vcvt_n_u32_f32`: floats to unsigned integers

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcvt`

```rust
/// Fixed-point convert to unsigned fixed-point, rounding toward zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvt_n_u16_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcvt_n_u16_f16(a: float16x4_t, const N: i32) -> uint16x4_t;

/// Fixed-point convert to unsigned fixed-point, rounding toward zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtq_n_u16_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcvtq_n_u16_f16(a: float16x8_t, const N: i32) -> uint16x8_t;

/// Floating-point convert to fixed-point, rounding toward zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvt_n_u32_f32)
#[target_feature(enable = "neon")]
pub fn vcvt_n_u32_f32(a: float32x2_t, const N: i32) -> uint32x2_t;

/// Floating-point convert to fixed-point, rounding toward zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtq_n_u32_f32)
#[target_feature(enable = "neon")]
pub fn vcvtq_n_u32_f32(a: float32x4_t, const N: i32) -> uint32x4_t;

/// Floating-point convert to unsigned fixed-point, rounding toward zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvt_u16_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcvt_u16_f16(a: float16x4_t) -> uint16x4_t;

/// Floating-point convert to unsigned fixed-point, rounding toward zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtq_u16_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcvtq_u16_f16(a: float16x8_t) -> uint16x8_t;

/// Floating-point convert to unsigned fixed-point, rounding toward zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvt_u32_f32)
#[target_feature(enable = "neon")]
pub fn vcvt_u32_f32(a: float32x2_t) -> uint32x2_t;
```

```rust
/// Floating-point convert to unsigned fixed-point, rounding toward zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcvtq_u32_f32)
#[target_feature(enable = "neon")]
pub fn vcvtq_u32_f32(a: float32x4_t) -> uint32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L9257).
