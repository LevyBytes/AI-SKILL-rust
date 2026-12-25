# NEON `vhadd` and `vhaddq`: halving add

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vhadd`

```rust
/// Halving add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vhadd_s8)
#[target_feature(enable = "neon")]
pub fn vhadd_s8(a: int8x8_t, b: int8x8_t) -> int8x8_t;

/// Halving add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vhaddq_s8)
#[target_feature(enable = "neon")]
pub fn vhaddq_s8(a: int8x16_t, b: int8x16_t) -> int8x16_t;

/// Halving add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vhadd_s16)
#[target_feature(enable = "neon")]
pub fn vhadd_s16(a: int16x4_t, b: int16x4_t) -> int16x4_t;

/// Halving add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vhaddq_s16)
#[target_feature(enable = "neon")]
pub fn vhaddq_s16(a: int16x8_t, b: int16x8_t) -> int16x8_t;

/// Halving add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vhadd_s32)
#[target_feature(enable = "neon")]
pub fn vhadd_s32(a: int32x2_t, b: int32x2_t) -> int32x2_t;

/// Halving add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vhaddq_s32)
#[target_feature(enable = "neon")]
pub fn vhaddq_s32(a: int32x4_t, b: int32x4_t) -> int32x4_t;

/// Halving add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vhadd_u8)
#[target_feature(enable = "neon")]
pub fn vhadd_u8(a: uint8x8_t, b: uint8x8_t) -> uint8x8_t;

/// Halving add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vhaddq_u8)
#[target_feature(enable = "neon")]
pub fn vhaddq_u8(a: uint8x16_t, b: uint8x16_t) -> uint8x16_t;
```

```rust
/// Halving add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vhadd_u16)
#[target_feature(enable = "neon")]
pub fn vhadd_u16(a: uint16x4_t, b: uint16x4_t) -> uint16x4_t;

/// Halving add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vhaddq_u16)
#[target_feature(enable = "neon")]
pub fn vhaddq_u16(a: uint16x8_t, b: uint16x8_t) -> uint16x8_t;

/// Halving add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vhadd_u32)
#[target_feature(enable = "neon")]
pub fn vhadd_u32(a: uint32x2_t, b: uint32x2_t) -> uint32x2_t;

/// Halving add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vhaddq_u32)
#[target_feature(enable = "neon")]
pub fn vhaddq_u32(a: uint32x4_t, b: uint32x4_t) -> uint32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L17545).
