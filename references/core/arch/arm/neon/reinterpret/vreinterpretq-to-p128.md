# NEON `vreinterpretq_p128`: reading a Q register as one `p128`

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vreinterpret`

```rust
/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p128_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p128_f16(a: float16x8_t) -> u128;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p128_f32)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p128_f32(a: float32x4_t) -> u128;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p128_s8)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p128_s8(a: int8x16_t) -> u128;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p128_s16)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p128_s16(a: int16x8_t) -> u128;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p128_s32)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p128_s32(a: int32x4_t) -> u128;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p128_s64)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p128_s64(a: int64x2_t) -> u128;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p128_u8)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p128_u8(a: uint8x16_t) -> u128;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p128_u16)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p128_u16(a: uint16x8_t) -> u128;
```

```rust
/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p128_u32)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p128_u32(a: uint32x4_t) -> u128;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p128_u64)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p128_u64(a: uint64x2_t) -> u128;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p128_p8)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p128_p8(a: poly8x16_t) -> u128;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p128_p16)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p128_p16(a: poly16x8_t) -> u128;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p128_p64)
#[target_feature(enable = "neon,aes")]
pub fn vreinterpretq_p128_p64(a: poly64x2_t) -> u128;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L44137).
