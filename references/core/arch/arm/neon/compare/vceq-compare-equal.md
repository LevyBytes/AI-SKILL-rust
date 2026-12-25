# NEON `vceq`: equality of 64-bit vectors

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vce`

```rust
/// Floating-point compare equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vceq_f16(a: float16x4_t, b: float16x4_t) -> uint16x4_t;

/// Floating-point compare equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceq_f32)
#[target_feature(enable = "neon")]
pub fn vceq_f32(a: float32x2_t, b: float32x2_t) -> uint32x2_t;

/// Compare bitwise Equal (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceq_s8)
#[target_feature(enable = "neon")]
pub fn vceq_s8(a: int8x8_t, b: int8x8_t) -> uint8x8_t;

/// Compare bitwise Equal (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceq_s16)
#[target_feature(enable = "neon")]
pub fn vceq_s16(a: int16x4_t, b: int16x4_t) -> uint16x4_t;

/// Compare bitwise Equal (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceq_s32)
#[target_feature(enable = "neon")]
pub fn vceq_s32(a: int32x2_t, b: int32x2_t) -> uint32x2_t;

/// Compare bitwise Equal (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceq_u8)
#[target_feature(enable = "neon")]
pub fn vceq_u8(a: uint8x8_t, b: uint8x8_t) -> uint8x8_t;

/// Compare bitwise Equal (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceq_u16)
#[target_feature(enable = "neon")]
pub fn vceq_u16(a: uint16x4_t, b: uint16x4_t) -> uint16x4_t;

/// Compare bitwise Equal (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceq_u32)
#[target_feature(enable = "neon")]
pub fn vceq_u32(a: uint32x2_t, b: uint32x2_t) -> uint32x2_t;
```

```rust
/// Compare bitwise Equal (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceq_p8)
#[target_feature(enable = "neon")]
pub fn vceq_p8(a: poly8x8_t, b: poly8x8_t) -> uint8x8_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L5185).
