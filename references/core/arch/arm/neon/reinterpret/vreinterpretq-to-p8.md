# NEON `vreinterpretq_p8`: reading a Q register as `p8` lanes

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vreinterpret`

```rust
/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p8_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p8_f16(a: float16x8_t) -> poly8x16_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p8_s8)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p8_s8(a: int8x16_t) -> poly8x16_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p8_u8)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p8_u8(a: uint8x16_t) -> poly8x16_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p8_f32)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p8_f32(a: float32x4_t) -> poly8x16_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p8_s16)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p8_s16(a: int16x8_t) -> poly8x16_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p8_s32)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p8_s32(a: int32x4_t) -> poly8x16_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p8_s64)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p8_s64(a: int64x2_t) -> poly8x16_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p8_u16)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p8_u16(a: uint16x8_t) -> poly8x16_t;
```

```rust
/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p8_u32)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p8_u32(a: uint32x4_t) -> poly8x16_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p8_u64)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p8_u64(a: uint64x2_t) -> poly8x16_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p8_p16)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p8_p16(a: poly16x8_t) -> poly8x16_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p8_p64)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p8_p64(a: poly64x2_t) -> poly8x16_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p8_p128)
#[target_feature(enable = "neon,aes")]
pub fn vreinterpretq_p8_p128(a: u128) -> poly8x16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L42615).
