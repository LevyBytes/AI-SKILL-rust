# NEON `vreinterpretq_u16`: reading a Q register as `u16` lanes

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vreinterpret`

```rust
/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_u16_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vreinterpretq_u16_f16(a: float16x8_t) -> uint16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_u16_s16)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_u16_s16(a: int16x8_t) -> uint16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_u16_p16)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_u16_p16(a: poly16x8_t) -> uint16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_u16_f32)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_u16_f32(a: float32x4_t) -> uint16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_u16_s8)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_u16_s8(a: int8x16_t) -> uint16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_u16_s32)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_u16_s32(a: int32x4_t) -> uint16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_u16_s64)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_u16_s64(a: int64x2_t) -> uint16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_u16_u8)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_u16_u8(a: uint8x16_t) -> uint16x8_t;
```

```rust
/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_u16_u32)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_u16_u32(a: uint32x4_t) -> uint16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_u16_u64)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_u16_u64(a: uint64x2_t) -> uint16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_u16_p8)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_u16_p8(a: poly8x16_t) -> uint16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_u16_p64)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_u16_p64(a: poly64x2_t) -> uint16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_u16_p128)
#[target_feature(enable = "neon,aes")]
pub fn vreinterpretq_u16_p128(a: u128) -> uint16x8_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L43077).
