# AArch64 NEON `vtrn1`: transposing two D registers, first result

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vtrn1`

```rust
/// Transpose vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtrn1_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vtrn1_f16(a: float16x4_t, b: float16x4_t) -> float16x4_t;

/// Transpose vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtrn1_f32)
#[target_feature(enable = "neon")]
pub fn vtrn1_f32(a: float32x2_t, b: float32x2_t) -> float32x2_t;

/// Transpose vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtrn1_s32)
#[target_feature(enable = "neon")]
pub fn vtrn1_s32(a: int32x2_t, b: int32x2_t) -> int32x2_t;

/// Transpose vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtrn1_u32)
#[target_feature(enable = "neon")]
pub fn vtrn1_u32(a: uint32x2_t, b: uint32x2_t) -> uint32x2_t;

/// Transpose vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtrn1_s8)
#[target_feature(enable = "neon")]
pub fn vtrn1_s8(a: int8x8_t, b: int8x8_t) -> int8x8_t;

/// Transpose vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtrn1_s16)
#[target_feature(enable = "neon")]
pub fn vtrn1_s16(a: int16x4_t, b: int16x4_t) -> int16x4_t;

/// Transpose vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtrn1_u8)
#[target_feature(enable = "neon")]
pub fn vtrn1_u8(a: uint8x8_t, b: uint8x8_t) -> uint8x8_t;

/// Transpose vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtrn1_u16)
#[target_feature(enable = "neon")]
pub fn vtrn1_u16(a: uint16x4_t, b: uint16x4_t) -> uint16x4_t;
```

```rust
/// Transpose vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtrn1_p8)
#[target_feature(enable = "neon")]
pub fn vtrn1_p8(a: poly8x8_t, b: poly8x8_t) -> poly8x8_t;

/// Transpose vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtrn1_p16)
#[target_feature(enable = "neon")]
pub fn vtrn1_p16(a: poly16x4_t, b: poly16x4_t) -> poly16x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L26470).
