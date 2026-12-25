# NEON `vpaddl` and `vpaddlq`: pairwise add into wider lanes

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vpaddl`

```rust
/// Signed Add and Accumulate Long Pairwise.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpaddl_s8)
#[target_feature(enable = "neon")]
pub fn vpaddl_s8(a: int8x8_t) -> int16x4_t;

/// Signed Add and Accumulate Long Pairwise.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpaddlq_s8)
#[target_feature(enable = "neon")]
pub fn vpaddlq_s8(a: int8x16_t) -> int16x8_t;

/// Signed Add and Accumulate Long Pairwise.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpaddl_s16)
#[target_feature(enable = "neon")]
pub fn vpaddl_s16(a: int16x4_t) -> int32x2_t;

/// Signed Add and Accumulate Long Pairwise.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpaddlq_s16)
#[target_feature(enable = "neon")]
pub fn vpaddlq_s16(a: int16x8_t) -> int32x4_t;

/// Signed Add and Accumulate Long Pairwise.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpaddl_s32)
#[target_feature(enable = "neon")]
pub fn vpaddl_s32(a: int32x2_t) -> int64x1_t;

/// Signed Add and Accumulate Long Pairwise.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpaddlq_s32)
#[target_feature(enable = "neon")]
pub fn vpaddlq_s32(a: int32x4_t) -> int64x2_t;

/// Unsigned Add and Accumulate Long Pairwise.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpaddl_u8)
#[target_feature(enable = "neon")]
pub fn vpaddl_u8(a: uint8x8_t) -> uint16x4_t;

/// Unsigned Add and Accumulate Long Pairwise.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpaddlq_u8)
#[target_feature(enable = "neon")]
pub fn vpaddlq_u8(a: uint8x16_t) -> uint16x8_t;
```

```rust
/// Unsigned Add and Accumulate Long Pairwise.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpaddl_u16)
#[target_feature(enable = "neon")]
pub fn vpaddl_u16(a: uint16x4_t) -> uint32x2_t;

/// Unsigned Add and Accumulate Long Pairwise.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpaddlq_u16)
#[target_feature(enable = "neon")]
pub fn vpaddlq_u16(a: uint16x8_t) -> uint32x4_t;

/// Unsigned Add and Accumulate Long Pairwise.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpaddl_u32)
#[target_feature(enable = "neon")]
pub fn vpaddl_u32(a: uint32x2_t) -> uint64x1_t;

/// Unsigned Add and Accumulate Long Pairwise.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpaddlq_u32)
#[target_feature(enable = "neon")]
pub fn vpaddlq_u32(a: uint32x4_t) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L35821).
