# AArch64 NEON `vcltz` and `vcltzq`: lanes below zero

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcltz`

```rust
/// Floating-point compare less than zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcltz_f32)
#[target_feature(enable = "neon")]
pub fn vcltz_f32(a: float32x2_t) -> uint32x2_t;

/// Floating-point compare less than zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcltzq_f32)
#[target_feature(enable = "neon")]
pub fn vcltzq_f32(a: float32x4_t) -> uint32x4_t;

/// Floating-point compare less than zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcltz_f64)
#[target_feature(enable = "neon")]
pub fn vcltz_f64(a: float64x1_t) -> uint64x1_t;

/// Floating-point compare less than zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcltzq_f64)
#[target_feature(enable = "neon")]
pub fn vcltzq_f64(a: float64x2_t) -> uint64x2_t;

/// Compare signed less than zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcltz_s8)
#[target_feature(enable = "neon")]
pub fn vcltz_s8(a: int8x8_t) -> uint8x8_t;

/// Compare signed less than zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcltzq_s8)
#[target_feature(enable = "neon")]
pub fn vcltzq_s8(a: int8x16_t) -> uint8x16_t;

/// Compare signed less than zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcltz_s16)
#[target_feature(enable = "neon")]
pub fn vcltz_s16(a: int16x4_t) -> uint16x4_t;

/// Compare signed less than zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcltzq_s16)
#[target_feature(enable = "neon")]
pub fn vcltzq_s16(a: int16x8_t) -> uint16x8_t;
```

```rust
/// Compare signed less than zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcltz_s32)
#[target_feature(enable = "neon")]
pub fn vcltz_s32(a: int32x2_t) -> uint32x2_t;

/// Compare signed less than zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcltzq_s32)
#[target_feature(enable = "neon")]
pub fn vcltzq_s32(a: int32x4_t) -> uint32x4_t;

/// Compare signed less than zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcltz_s64)
#[target_feature(enable = "neon")]
pub fn vcltz_s64(a: int64x1_t) -> uint64x1_t;

/// Compare signed less than zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcltzq_s64)
#[target_feature(enable = "neon")]
pub fn vcltzq_s64(a: int64x2_t) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L2992).
