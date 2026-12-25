# NEON `vreinterpretq_p16`: reading a Q register as `p16` lanes

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vreinterpret`

```rust
/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p16_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p16_f16(a: float16x8_t) -> poly16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p16_s16)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p16_s16(a: int16x8_t) -> poly16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p16_u16)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p16_u16(a: uint16x8_t) -> poly16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p16_f32)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p16_f32(a: float32x4_t) -> poly16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p16_s8)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p16_s8(a: int8x16_t) -> poly16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p16_s32)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p16_s32(a: int32x4_t) -> poly16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p16_s64)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p16_s64(a: int64x2_t) -> poly16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p16_u8)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p16_u8(a: uint8x16_t) -> poly16x8_t;
```

```rust
/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p16_u32)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p16_u32(a: uint32x4_t) -> poly16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p16_u64)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p16_u64(a: uint64x2_t) -> poly16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p16_p8)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p16_p8(a: poly8x16_t) -> poly16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p16_p64)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p16_p64(a: poly64x2_t) -> poly16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p16_p128)
#[target_feature(enable = "neon,aes")]
pub fn vreinterpretq_p16_p128(a: u128) -> poly16x8_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L43099).
