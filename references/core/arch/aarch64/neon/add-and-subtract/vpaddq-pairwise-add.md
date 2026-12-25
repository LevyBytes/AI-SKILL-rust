# AArch64 NEON `vpaddq`: adding neighbouring lanes of two Q registers

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vpadd`

```rust
/// Floating-point add pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpaddq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vpaddq_f16(a: float16x8_t, b: float16x8_t) -> float16x8_t;

/// Floating-point add pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpaddq_f32)
#[target_feature(enable = "neon")]
pub fn vpaddq_f32(a: float32x4_t, b: float32x4_t) -> float32x4_t;

/// Floating-point add pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpaddq_f64)
#[target_feature(enable = "neon")]
pub fn vpaddq_f64(a: float64x2_t, b: float64x2_t) -> float64x2_t;

/// Add Pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpaddq_s8)
#[target_feature(enable = "neon")]
pub fn vpaddq_s8(a: int8x16_t, b: int8x16_t) -> int8x16_t;

/// Add Pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpaddq_s16)
#[target_feature(enable = "neon")]
pub fn vpaddq_s16(a: int16x8_t, b: int16x8_t) -> int16x8_t;

/// Add Pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpaddq_s32)
#[target_feature(enable = "neon")]
pub fn vpaddq_s32(a: int32x4_t, b: int32x4_t) -> int32x4_t;

/// Add Pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpaddq_s64)
#[target_feature(enable = "neon")]
pub fn vpaddq_s64(a: int64x2_t, b: int64x2_t) -> int64x2_t;

/// Add Pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpaddq_u8)
#[target_feature(enable = "neon")]
pub fn vpaddq_u8(a: uint8x16_t, b: uint8x16_t) -> uint8x16_t;
```

```rust
/// Add Pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpaddq_u16)
#[target_feature(enable = "neon")]
pub fn vpaddq_u16(a: uint16x8_t, b: uint16x8_t) -> uint16x8_t;

/// Add Pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpaddq_u32)
#[target_feature(enable = "neon")]
pub fn vpaddq_u32(a: uint32x4_t, b: uint32x4_t) -> uint32x4_t;

/// Add Pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpaddq_u64)
#[target_feature(enable = "neon")]
pub fn vpaddq_u64(a: uint64x2_t, b: uint64x2_t) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L14252).
