# NEON `vreinterpret_s16`: reading a D register as `s16` lanes

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vreinterpret`

```rust
/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_s16_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vreinterpret_s16_f16(a: float16x4_t) -> int16x4_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_s16_u16)
#[target_feature(enable = "neon")]
pub fn vreinterpret_s16_u16(a: uint16x4_t) -> int16x4_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_s16_p16)
#[target_feature(enable = "neon")]
pub fn vreinterpret_s16_p16(a: poly16x4_t) -> int16x4_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_s16_f32)
#[target_feature(enable = "neon")]
pub fn vreinterpret_s16_f32(a: float32x2_t) -> int16x4_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_s16_s8)
#[target_feature(enable = "neon")]
pub fn vreinterpret_s16_s8(a: int8x8_t) -> int16x4_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_s16_s32)
#[target_feature(enable = "neon")]
pub fn vreinterpret_s16_s32(a: int32x2_t) -> int16x4_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_s16_s64)
#[target_feature(enable = "neon")]
pub fn vreinterpret_s16_s64(a: int64x1_t) -> int16x4_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_s16_u8)
#[target_feature(enable = "neon")]
pub fn vreinterpret_s16_u8(a: uint8x8_t) -> int16x4_t;
```

```rust
/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_s16_u32)
#[target_feature(enable = "neon")]
pub fn vreinterpret_s16_u32(a: uint32x2_t) -> int16x4_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_s16_u64)
#[target_feature(enable = "neon")]
pub fn vreinterpret_s16_u64(a: uint64x1_t) -> int16x4_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_s16_p8)
#[target_feature(enable = "neon")]
pub fn vreinterpret_s16_p8(a: poly8x8_t) -> int16x4_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_s16_p64)
#[target_feature(enable = "neon")]
pub fn vreinterpret_s16_p64(a: poly64x1_t) -> int16x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L42989).
