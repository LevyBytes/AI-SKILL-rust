# AArch64 NEON `vaddv` and `vaddvq` for floats and signed integers: sum of all lanes

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vaddv`

```rust
/// Floating-point add across vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddv_f32)
#[target_feature(enable = "neon")]
pub fn vaddv_f32(a: float32x2_t) -> f32;

/// Floating-point add across vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddvq_f32)
#[target_feature(enable = "neon")]
pub fn vaddvq_f32(a: float32x4_t) -> f32;

/// Floating-point add across vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddvq_f64)
#[target_feature(enable = "neon")]
pub fn vaddvq_f64(a: float64x2_t) -> f64;

/// Add across vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddv_s32)
#[target_feature(enable = "neon")]
pub fn vaddv_s32(a: int32x2_t) -> i32;

/// Add across vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddv_s8)
#[target_feature(enable = "neon")]
pub fn vaddv_s8(a: int8x8_t) -> i8;

/// Add across vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddvq_s8)
#[target_feature(enable = "neon")]
pub fn vaddvq_s8(a: int8x16_t) -> i8;

/// Add across vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddv_s16)
#[target_feature(enable = "neon")]
pub fn vaddv_s16(a: int16x4_t) -> i16;

/// Add across vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddvq_s16)
#[target_feature(enable = "neon")]
pub fn vaddvq_s16(a: int16x8_t) -> i16;
```

```rust
/// Add across vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddvq_s32)
#[target_feature(enable = "neon")]
pub fn vaddvq_s32(a: int32x4_t) -> i32;

/// Add across vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddvq_s64)
#[target_feature(enable = "neon")]
pub fn vaddvq_s64(a: int64x2_t) -> i64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L573).
