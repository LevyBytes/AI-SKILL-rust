# AArch64 NEON `vceqz` and `vceqzq` for floats and signed integers: comparison with zero

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vceqz`

```rust
/// Floating-point compare bitwise equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqz_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vceqz_f16(a: float16x4_t) -> uint16x4_t;

/// Floating-point compare bitwise equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqzq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vceqzq_f16(a: float16x8_t) -> uint16x8_t;

/// Floating-point compare bitwise equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqz_f32)
#[target_feature(enable = "neon")]
pub fn vceqz_f32(a: float32x2_t) -> uint32x2_t;

/// Floating-point compare bitwise equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqzq_f32)
#[target_feature(enable = "neon")]
pub fn vceqzq_f32(a: float32x4_t) -> uint32x4_t;

/// Floating-point compare bitwise equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqz_f64)
#[target_feature(enable = "neon")]
pub fn vceqz_f64(a: float64x1_t) -> uint64x1_t;

/// Floating-point compare bitwise equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqzq_f64)
#[target_feature(enable = "neon")]
pub fn vceqzq_f64(a: float64x2_t) -> uint64x2_t;

/// Signed compare bitwise equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqz_s8)
#[target_feature(enable = "neon")]
pub fn vceqz_s8(a: int8x8_t) -> uint8x8_t;
```

```rust
/// Signed compare bitwise equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqzq_s8)
#[target_feature(enable = "neon")]
pub fn vceqzq_s8(a: int8x16_t) -> uint8x16_t;

/// Signed compare bitwise equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqz_s16)
#[target_feature(enable = "neon")]
pub fn vceqz_s16(a: int16x4_t) -> uint16x4_t;

/// Signed compare bitwise equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqzq_s16)
#[target_feature(enable = "neon")]
pub fn vceqzq_s16(a: int16x8_t) -> uint16x8_t;

/// Signed compare bitwise equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqz_s32)
#[target_feature(enable = "neon")]
pub fn vceqz_s32(a: int32x2_t) -> uint32x2_t;

/// Signed compare bitwise equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqzq_s32)
#[target_feature(enable = "neon")]
pub fn vceqzq_s32(a: int32x4_t) -> uint32x4_t;

/// Signed compare bitwise equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqz_s64)
#[target_feature(enable = "neon")]
pub fn vceqz_s64(a: int64x1_t) -> uint64x1_t;

/// Signed compare bitwise equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqzq_s64)
#[target_feature(enable = "neon")]
pub fn vceqzq_s64(a: int64x2_t) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L1814).
