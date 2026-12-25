# AArch64 NEON `vreinterpret` from `f64` to `s16`, `s32`, `u8`, `u16`, `u32`, `p8`, `p16` and `p128`: bit casts

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vreinterpret`

```rust
/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_s16_f64)
#[target_feature(enable = "neon")]
pub fn vreinterpret_s16_f64(a: float64x1_t) -> int16x4_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_s16_f64)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_s16_f64(a: float64x2_t) -> int16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_s32_f64)
#[target_feature(enable = "neon")]
pub fn vreinterpret_s32_f64(a: float64x1_t) -> int32x2_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_s32_f64)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_s32_f64(a: float64x2_t) -> int32x4_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_u8_f64)
#[target_feature(enable = "neon")]
pub fn vreinterpret_u8_f64(a: float64x1_t) -> uint8x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_u8_f64)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_u8_f64(a: float64x2_t) -> uint8x16_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_u16_f64)
#[target_feature(enable = "neon")]
pub fn vreinterpret_u16_f64(a: float64x1_t) -> uint16x4_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_u16_f64)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_u16_f64(a: float64x2_t) -> uint16x8_t;
```

```rust
/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_u32_f64)
#[target_feature(enable = "neon")]
pub fn vreinterpret_u32_f64(a: float64x1_t) -> uint32x2_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_u32_f64)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_u32_f64(a: float64x2_t) -> uint32x4_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_p8_f64)
#[target_feature(enable = "neon")]
pub fn vreinterpret_p8_f64(a: float64x1_t) -> poly8x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p8_f64)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p8_f64(a: float64x2_t) -> poly8x16_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_p16_f64)
#[target_feature(enable = "neon")]
pub fn vreinterpret_p16_f64(a: float64x1_t) -> poly16x4_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p16_f64)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p16_f64(a: float64x2_t) -> poly16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p128_f64)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p128_f64(a: float64x2_t) -> u128;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L21478).
