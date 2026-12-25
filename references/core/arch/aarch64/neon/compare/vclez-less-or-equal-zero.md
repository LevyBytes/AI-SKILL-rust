# AArch64 NEON `vclez` and `vclezq`: lanes at or below zero

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vclez`

```rust
/// Floating-point compare less than or equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclez_f32)
#[target_feature(enable = "neon")]
pub fn vclez_f32(a: float32x2_t) -> uint32x2_t;

/// Floating-point compare less than or equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclezq_f32)
#[target_feature(enable = "neon")]
pub fn vclezq_f32(a: float32x4_t) -> uint32x4_t;

/// Floating-point compare less than or equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclez_f64)
#[target_feature(enable = "neon")]
pub fn vclez_f64(a: float64x1_t) -> uint64x1_t;

/// Floating-point compare less than or equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclezq_f64)
#[target_feature(enable = "neon")]
pub fn vclezq_f64(a: float64x2_t) -> uint64x2_t;

/// Compare signed less than or equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclez_s8)
#[target_feature(enable = "neon")]
pub fn vclez_s8(a: int8x8_t) -> uint8x8_t;

/// Compare signed less than or equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclezq_s8)
#[target_feature(enable = "neon")]
pub fn vclezq_s8(a: int8x16_t) -> uint8x16_t;

/// Compare signed less than or equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclez_s16)
#[target_feature(enable = "neon")]
pub fn vclez_s16(a: int16x4_t) -> uint16x4_t;

/// Compare signed less than or equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclezq_s16)
#[target_feature(enable = "neon")]
pub fn vclezq_s16(a: int16x8_t) -> uint16x8_t;
```

```rust
/// Compare signed less than or equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclez_s32)
#[target_feature(enable = "neon")]
pub fn vclez_s32(a: int32x2_t) -> uint32x2_t;

/// Compare signed less than or equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclezq_s32)
#[target_feature(enable = "neon")]
pub fn vclezq_s32(a: int32x4_t) -> uint32x4_t;

/// Compare signed less than or equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclez_s64)
#[target_feature(enable = "neon")]
pub fn vclez_s64(a: int64x1_t) -> uint64x1_t;

/// Compare signed less than or equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclezq_s64)
#[target_feature(enable = "neon")]
pub fn vclezq_s64(a: int64x2_t) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L2735).
