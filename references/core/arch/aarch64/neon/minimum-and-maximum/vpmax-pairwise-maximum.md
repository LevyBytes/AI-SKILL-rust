# AArch64 NEON `vpmaxq`, `vpmax_f16`, `vpmaxqd_f64` and `vpmaxs_f32`: maximum of neighbouring lanes

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vpmax`

```rust
/// Floating-point add pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpmax_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vpmax_f16(a: float16x4_t, b: float16x4_t) -> float16x4_t;

/// Floating-point add pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpmaxq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vpmaxq_f16(a: float16x8_t, b: float16x8_t) -> float16x8_t;

/// Folding maximum of adjacent pairs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpmaxq_f32)
#[target_feature(enable = "neon")]
pub fn vpmaxq_f32(a: float32x4_t, b: float32x4_t) -> float32x4_t;

/// Folding maximum of adjacent pairs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpmaxq_f64)
#[target_feature(enable = "neon")]
pub fn vpmaxq_f64(a: float64x2_t, b: float64x2_t) -> float64x2_t;

/// Folding maximum of adjacent pairs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpmaxq_s8)
#[target_feature(enable = "neon")]
pub fn vpmaxq_s8(a: int8x16_t, b: int8x16_t) -> int8x16_t;

/// Folding maximum of adjacent pairs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpmaxq_s16)
#[target_feature(enable = "neon")]
pub fn vpmaxq_s16(a: int16x8_t, b: int16x8_t) -> int16x8_t;

/// Folding maximum of adjacent pairs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpmaxq_s32)
#[target_feature(enable = "neon")]
pub fn vpmaxq_s32(a: int32x4_t, b: int32x4_t) -> int32x4_t;
```

```rust
/// Folding maximum of adjacent pairs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpmaxq_u8)
#[target_feature(enable = "neon")]
pub fn vpmaxq_u8(a: uint8x16_t, b: uint8x16_t) -> uint8x16_t;

/// Folding maximum of adjacent pairs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpmaxq_u16)
#[target_feature(enable = "neon")]
pub fn vpmaxq_u16(a: uint16x8_t, b: uint16x8_t) -> uint16x8_t;

/// Folding maximum of adjacent pairs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpmaxq_u32)
#[target_feature(enable = "neon")]
pub fn vpmaxq_u32(a: uint32x4_t, b: uint32x4_t) -> uint32x4_t;
```

## `vpmaxqd`

```rust
/// Floating-point maximum pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpmaxqd_f64)
#[target_feature(enable = "neon")]
pub fn vpmaxqd_f64(a: float64x2_t) -> f64;
```

## `vpmaxs`

```rust
/// Floating-point maximum pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpmaxs_f32)
#[target_feature(enable = "neon")]
pub fn vpmaxs_f32(a: float32x2_t) -> f32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L14607).
