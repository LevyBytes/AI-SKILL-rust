# NEON `vreinterpretq_f16`: reading a Q register as `f16` lanes

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vreinterpret`

```rust
/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_f16_f32)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vreinterpretq_f16_f32(a: float32x4_t) -> float16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_f16_s8)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vreinterpretq_f16_s8(a: int8x16_t) -> float16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_f16_s32)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vreinterpretq_f16_s32(a: int32x4_t) -> float16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_f16_s64)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vreinterpretq_f16_s64(a: int64x2_t) -> float16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_f16_u8)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vreinterpretq_f16_u8(a: uint8x16_t) -> float16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_f16_u32)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vreinterpretq_f16_u32(a: uint32x4_t) -> float16x8_t;
```

```rust
/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_f16_u64)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vreinterpretq_f16_u64(a: uint64x2_t) -> float16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_f16_p8)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vreinterpretq_f16_p8(a: poly8x16_t) -> float16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_f16_s16)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vreinterpretq_f16_s16(a: int16x8_t) -> float16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_f16_u16)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vreinterpretq_f16_u16(a: uint16x8_t) -> float16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_f16_p16)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vreinterpretq_f16_p16(a: poly16x8_t) -> float16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_f16_p128)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vreinterpretq_f16_p128(a: u128) -> float16x8_t;
```

```rust
/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_f16_p64)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vreinterpretq_f16_p64(a: poly64x2_t) -> float16x8_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L42659).
