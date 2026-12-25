# NEON `vget_high`: the upper half of a Q register

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vget_high`

```rust
/// Duplicate vector element to vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vget_high_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vget_high_f16(a: float16x8_t) -> float16x4_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vget_high_f32)
#[target_feature(enable = "neon")]
pub fn vget_high_f32(a: float32x4_t) -> float32x2_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vget_high_p16)
#[target_feature(enable = "neon")]
pub fn vget_high_p16(a: poly16x8_t) -> poly16x4_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vget_high_p8)
#[target_feature(enable = "neon")]
pub fn vget_high_p8(a: poly8x16_t) -> poly8x8_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vget_high_s16)
#[target_feature(enable = "neon")]
pub fn vget_high_s16(a: int16x8_t) -> int16x4_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vget_high_s32)
#[target_feature(enable = "neon")]
pub fn vget_high_s32(a: int32x4_t) -> int32x2_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vget_high_s8)
#[target_feature(enable = "neon")]
pub fn vget_high_s8(a: int8x16_t) -> int8x8_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vget_high_u16)
#[target_feature(enable = "neon")]
pub fn vget_high_u16(a: uint16x8_t) -> uint16x4_t;
```

```rust
/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vget_high_u32)
#[target_feature(enable = "neon")]
pub fn vget_high_u32(a: uint32x4_t) -> uint32x2_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vget_high_u8)
#[target_feature(enable = "neon")]
pub fn vget_high_u8(a: uint8x16_t) -> uint8x8_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vget_high_p64)
#[target_feature(enable = "neon")]
pub fn vget_high_p64(a: poly64x2_t) -> poly64x1_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vget_high_s64)
#[target_feature(enable = "neon")]
pub fn vget_high_s64(a: int64x2_t) -> int64x1_t;

/// Duplicate vector element to vector or scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vget_high_u64)
#[target_feature(enable = "neon")]
pub fn vget_high_u64(a: uint64x2_t) -> uint64x1_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L15211).
