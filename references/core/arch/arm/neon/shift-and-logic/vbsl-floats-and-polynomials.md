# NEON `vbsl` and `vbslq` for `f16`, `f32`, `p8` and `p16`: bitwise select

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vbsl`

```rust
/// Bitwise Select.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vbsl_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vbsl_f16(a: uint16x4_t, b: float16x4_t, c: float16x4_t) -> float16x4_t;

/// Bitwise Select.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vbslq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vbslq_f16(a: uint16x8_t, b: float16x8_t, c: float16x8_t) -> float16x8_t;

/// Bitwise Select.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vbsl_f32)
#[target_feature(enable = "neon")]
pub fn vbsl_f32(a: uint32x2_t, b: float32x2_t, c: float32x2_t) -> float32x2_t;

/// Bitwise Select.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vbslq_f32)
#[target_feature(enable = "neon")]
pub fn vbslq_f32(a: uint32x4_t, b: float32x4_t, c: float32x4_t) -> float32x4_t;

/// Bitwise Select.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vbsl_p16)
#[target_feature(enable = "neon")]
pub fn vbsl_p16(a: uint16x4_t, b: poly16x4_t, c: poly16x4_t) -> poly16x4_t;

/// Bitwise Select.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vbsl_p8)
#[target_feature(enable = "neon")]
pub fn vbsl_p8(a: uint8x8_t, b: poly8x8_t, c: poly8x8_t) -> poly8x8_t;

/// Bitwise Select.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vbslq_p16)
#[target_feature(enable = "neon")]
pub fn vbslq_p16(a: uint16x8_t, b: poly16x8_t, c: poly16x8_t) -> poly16x8_t;
```

```rust
/// Bitwise Select.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vbslq_p8)
#[target_feature(enable = "neon")]
pub fn vbslq_p8(a: uint8x16_t, b: poly8x16_t, c: poly8x16_t) -> poly8x16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L4127).
