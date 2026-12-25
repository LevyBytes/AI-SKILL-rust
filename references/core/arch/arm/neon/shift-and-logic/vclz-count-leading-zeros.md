# NEON `vclz` and `vclzq`: counting leading zero bits

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vclz`

```rust
/// Count leading zero bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclz_s8)
#[target_feature(enable = "neon")]
pub fn vclz_s8(a: int8x8_t) -> int8x8_t;

/// Count leading zero bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclzq_s8)
#[target_feature(enable = "neon")]
pub fn vclzq_s8(a: int8x16_t) -> int8x16_t;

/// Count leading zero bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclz_s16)
#[target_feature(enable = "neon")]
pub fn vclz_s16(a: int16x4_t) -> int16x4_t;

/// Count leading zero bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclzq_s16)
#[target_feature(enable = "neon")]
pub fn vclzq_s16(a: int16x8_t) -> int16x8_t;

/// Count leading zero bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclz_s32)
#[target_feature(enable = "neon")]
pub fn vclz_s32(a: int32x2_t) -> int32x2_t;

/// Count leading zero bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclzq_s32)
#[target_feature(enable = "neon")]
pub fn vclzq_s32(a: int32x4_t) -> int32x4_t;

/// Count leading zero bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclz_u16)
#[target_feature(enable = "neon")]
pub fn vclz_u16(a: uint16x4_t) -> uint16x4_t;

/// Count leading zero bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclzq_u16)
#[target_feature(enable = "neon")]
pub fn vclzq_u16(a: uint16x8_t) -> uint16x8_t;
```

```rust
/// Count leading zero bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclz_u32)
#[target_feature(enable = "neon")]
pub fn vclz_u32(a: uint32x2_t) -> uint32x2_t;

/// Count leading zero bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclzq_u32)
#[target_feature(enable = "neon")]
pub fn vclzq_u32(a: uint32x4_t) -> uint32x4_t;

/// Count leading zero bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclz_u8)
#[target_feature(enable = "neon")]
pub fn vclz_u8(a: uint8x8_t) -> uint8x8_t;

/// Count leading zero bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclzq_u8)
#[target_feature(enable = "neon")]
pub fn vclzq_u8(a: uint8x16_t) -> uint8x16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L7400).
