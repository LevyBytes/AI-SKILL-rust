# NEON `vreinterpret_p64`: reading a D register as `p64` lanes

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vreinterpret`

```rust
/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_p64_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vreinterpret_p64_f16(a: float16x4_t) -> poly64x1_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_p64_s8)
#[target_feature(enable = "neon")]
pub fn vreinterpret_p64_s8(a: int8x8_t) -> poly64x1_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_p64_s16)
#[target_feature(enable = "neon")]
pub fn vreinterpret_p64_s16(a: int16x4_t) -> poly64x1_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_p64_s32)
#[target_feature(enable = "neon")]
pub fn vreinterpret_p64_s32(a: int32x2_t) -> poly64x1_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_p64_u8)
#[target_feature(enable = "neon")]
pub fn vreinterpret_p64_u8(a: uint8x8_t) -> poly64x1_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_p64_u16)
#[target_feature(enable = "neon")]
pub fn vreinterpret_p64_u16(a: uint16x4_t) -> poly64x1_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_p64_u32)
#[target_feature(enable = "neon")]
pub fn vreinterpret_p64_u32(a: uint32x2_t) -> poly64x1_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_p64_p8)
#[target_feature(enable = "neon")]
pub fn vreinterpret_p64_p8(a: poly8x8_t) -> poly64x1_t;
```

```rust
/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_p64_p16)
#[target_feature(enable = "neon")]
pub fn vreinterpret_p64_p16(a: poly16x4_t) -> poly64x1_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L44115).
