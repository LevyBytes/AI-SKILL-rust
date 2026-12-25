# NEON `vpadd`: adding neighbouring lanes of 64-bit vectors

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vpadd`

```rust
/// Floating-point add pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpadd_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vpadd_f16(a: float16x4_t, b: float16x4_t) -> float16x4_t;

/// Floating-point add pairwise
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpadd_f32)
#[target_feature(enable = "neon")]
pub fn vpadd_f32(a: float32x2_t, b: float32x2_t) -> float32x2_t;

/// Add pairwise.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpadd_s8)
#[target_feature(enable = "neon")]
pub fn vpadd_s8(a: int8x8_t, b: int8x8_t) -> int8x8_t;

/// Add pairwise.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpadd_s16)
#[target_feature(enable = "neon")]
pub fn vpadd_s16(a: int16x4_t, b: int16x4_t) -> int16x4_t;

/// Add pairwise.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpadd_s32)
#[target_feature(enable = "neon")]
pub fn vpadd_s32(a: int32x2_t, b: int32x2_t) -> int32x2_t;

/// Add pairwise.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpadd_u8)
#[target_feature(enable = "neon")]
pub fn vpadd_u8(a: uint8x8_t, b: uint8x8_t) -> uint8x8_t;

/// Add pairwise.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpadd_u16)
#[target_feature(enable = "neon")]
pub fn vpadd_u16(a: uint16x4_t, b: uint16x4_t) -> uint16x4_t;

/// Add pairwise.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpadd_u32)
#[target_feature(enable = "neon")]
pub fn vpadd_u32(a: uint32x2_t, b: uint32x2_t) -> uint32x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L35433).
