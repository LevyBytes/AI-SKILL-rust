# NEON `vorr` and `vorrq`: bitwise OR

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vorr` and `vorrq` for `s8`, `s16`, `s32` and `s64`

```rust
/// Vector bitwise or (immediate, inclusive)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vorr_s8)
#[target_feature(enable = "neon")]
pub fn vorr_s8(a: int8x8_t, b: int8x8_t) -> int8x8_t;

/// Vector bitwise or (immediate, inclusive)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vorrq_s8)
#[target_feature(enable = "neon")]
pub fn vorrq_s8(a: int8x16_t, b: int8x16_t) -> int8x16_t;

/// Vector bitwise or (immediate, inclusive)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vorr_s16)
#[target_feature(enable = "neon")]
pub fn vorr_s16(a: int16x4_t, b: int16x4_t) -> int16x4_t;

/// Vector bitwise or (immediate, inclusive)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vorrq_s16)
#[target_feature(enable = "neon")]
pub fn vorrq_s16(a: int16x8_t, b: int16x8_t) -> int16x8_t;

/// Vector bitwise or (immediate, inclusive)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vorr_s32)
#[target_feature(enable = "neon")]
pub fn vorr_s32(a: int32x2_t, b: int32x2_t) -> int32x2_t;

/// Vector bitwise or (immediate, inclusive)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vorrq_s32)
#[target_feature(enable = "neon")]
pub fn vorrq_s32(a: int32x4_t, b: int32x4_t) -> int32x4_t;

/// Vector bitwise or (immediate, inclusive)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vorr_s64)
#[target_feature(enable = "neon")]
pub fn vorr_s64(a: int64x1_t, b: int64x1_t) -> int64x1_t;

/// Vector bitwise or (immediate, inclusive)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vorrq_s64)
#[target_feature(enable = "neon")]
pub fn vorrq_s64(a: int64x2_t, b: int64x2_t) -> int64x2_t;
```

## `vorr` and `vorrq` for `u8`, `u16`, `u32` and `u64`

```rust
/// Vector bitwise or (immediate, inclusive)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vorr_u8)
#[target_feature(enable = "neon")]
pub fn vorr_u8(a: uint8x8_t, b: uint8x8_t) -> uint8x8_t;

/// Vector bitwise or (immediate, inclusive)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vorrq_u8)
#[target_feature(enable = "neon")]
pub fn vorrq_u8(a: uint8x16_t, b: uint8x16_t) -> uint8x16_t;

/// Vector bitwise or (immediate, inclusive)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vorr_u16)
#[target_feature(enable = "neon")]
pub fn vorr_u16(a: uint16x4_t, b: uint16x4_t) -> uint16x4_t;

/// Vector bitwise or (immediate, inclusive)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vorrq_u16)
#[target_feature(enable = "neon")]
pub fn vorrq_u16(a: uint16x8_t, b: uint16x8_t) -> uint16x8_t;

/// Vector bitwise or (immediate, inclusive)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vorr_u32)
#[target_feature(enable = "neon")]
pub fn vorr_u32(a: uint32x2_t, b: uint32x2_t) -> uint32x2_t;

/// Vector bitwise or (immediate, inclusive)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vorrq_u32)
#[target_feature(enable = "neon")]
pub fn vorrq_u32(a: uint32x4_t, b: uint32x4_t) -> uint32x4_t;

/// Vector bitwise or (immediate, inclusive)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vorr_u64)
#[target_feature(enable = "neon")]
pub fn vorr_u64(a: uint64x1_t, b: uint64x1_t) -> uint64x1_t;

/// Vector bitwise or (immediate, inclusive)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vorrq_u64)
#[target_feature(enable = "neon")]
pub fn vorrq_u64(a: uint64x2_t, b: uint64x2_t) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L34735).
