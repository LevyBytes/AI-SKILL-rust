# AArch64 NEON `vpminq`, `vpmin_f16`, `vpminqd_f64` and `vpmins_f32`: minimum of neighbouring lanes

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vpmin`

```rust
/// Floating-point add pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpmin_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vpmin_f16(a: float16x4_t, b: float16x4_t) -> float16x4_t;

/// Floating-point add pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpminq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vpminq_f16(a: float16x8_t, b: float16x8_t) -> float16x8_t;

/// Folding minimum of adjacent pairs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpminq_f32)
#[target_feature(enable = "neon")]
pub fn vpminq_f32(a: float32x4_t, b: float32x4_t) -> float32x4_t;

/// Folding minimum of adjacent pairs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpminq_f64)
#[target_feature(enable = "neon")]
pub fn vpminq_f64(a: float64x2_t, b: float64x2_t) -> float64x2_t;

/// Folding minimum of adjacent pairs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpminq_s8)
#[target_feature(enable = "neon")]
pub fn vpminq_s8(a: int8x16_t, b: int8x16_t) -> int8x16_t;

/// Folding minimum of adjacent pairs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpminq_s16)
#[target_feature(enable = "neon")]
pub fn vpminq_s16(a: int16x8_t, b: int16x8_t) -> int16x8_t;

/// Folding minimum of adjacent pairs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpminq_s32)
#[target_feature(enable = "neon")]
pub fn vpminq_s32(a: int32x4_t, b: int32x4_t) -> int32x4_t;
```

```rust
/// Folding minimum of adjacent pairs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpminq_u8)
#[target_feature(enable = "neon")]
pub fn vpminq_u8(a: uint8x16_t, b: uint8x16_t) -> uint8x16_t;

/// Folding minimum of adjacent pairs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpminq_u16)
#[target_feature(enable = "neon")]
pub fn vpminq_u16(a: uint16x8_t, b: uint16x8_t) -> uint16x8_t;

/// Folding minimum of adjacent pairs
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpminq_u32)
#[target_feature(enable = "neon")]
pub fn vpminq_u32(a: uint32x4_t, b: uint32x4_t) -> uint32x4_t;
```

## `vpminqd`

```rust
/// Floating-point minimum pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpminqd_f64)
#[target_feature(enable = "neon")]
pub fn vpminqd_f64(a: float64x2_t) -> f64;
```

## `vpmins`

```rust
/// Floating-point minimum pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpmins_f32)
#[target_feature(enable = "neon")]
pub fn vpmins_f32(a: float32x2_t) -> f32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L15318).
