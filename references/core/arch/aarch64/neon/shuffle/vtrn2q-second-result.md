# AArch64 NEON `vtrn2q`: transposing two Q registers, second result

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vtrn2q`

```rust
/// Transpose vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtrn2q_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vtrn2q_f16(a: float16x8_t, b: float16x8_t) -> float16x8_t;

/// Transpose vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtrn2q_f64)
#[target_feature(enable = "neon")]
pub fn vtrn2q_f64(a: float64x2_t, b: float64x2_t) -> float64x2_t;

/// Transpose vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtrn2q_s64)
#[target_feature(enable = "neon")]
pub fn vtrn2q_s64(a: int64x2_t, b: int64x2_t) -> int64x2_t;

/// Transpose vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtrn2q_u64)
#[target_feature(enable = "neon")]
pub fn vtrn2q_u64(a: uint64x2_t, b: uint64x2_t) -> uint64x2_t;

/// Transpose vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtrn2q_p64)
#[target_feature(enable = "neon")]
pub fn vtrn2q_p64(a: poly64x2_t, b: poly64x2_t) -> poly64x2_t;

/// Transpose vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtrn2q_f32)
#[target_feature(enable = "neon")]
pub fn vtrn2q_f32(a: float32x4_t, b: float32x4_t) -> float32x4_t;

/// Transpose vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtrn2q_s8)
#[target_feature(enable = "neon")]
pub fn vtrn2q_s8(a: int8x16_t, b: int8x16_t) -> int8x16_t;

/// Transpose vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtrn2q_s16)
#[target_feature(enable = "neon")]
pub fn vtrn2q_s16(a: int16x8_t, b: int16x8_t) -> int16x8_t;
```

```rust
/// Transpose vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtrn2q_s32)
#[target_feature(enable = "neon")]
pub fn vtrn2q_s32(a: int32x4_t, b: int32x4_t) -> int32x4_t;

/// Transpose vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtrn2q_u8)
#[target_feature(enable = "neon")]
pub fn vtrn2q_u8(a: uint8x16_t, b: uint8x16_t) -> uint8x16_t;

/// Transpose vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtrn2q_u16)
#[target_feature(enable = "neon")]
pub fn vtrn2q_u16(a: uint16x8_t, b: uint16x8_t) -> uint16x8_t;

/// Transpose vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtrn2q_u32)
#[target_feature(enable = "neon")]
pub fn vtrn2q_u32(a: uint32x4_t, b: uint32x4_t) -> uint32x4_t;

/// Transpose vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtrn2q_p8)
#[target_feature(enable = "neon")]
pub fn vtrn2q_p8(a: poly8x16_t, b: poly8x16_t) -> poly8x16_t;

/// Transpose vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtrn2q_p16)
#[target_feature(enable = "neon")]
pub fn vtrn2q_p16(a: poly16x8_t, b: poly16x8_t) -> poly16x8_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L27299).
