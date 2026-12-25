# NEON `vpadal` and `vpadalq`: pairwise widening add onto an accumulator

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vpadal`

```rust
/// Signed Add and Accumulate Long Pairwise.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpadal_s8)
#[target_feature(enable = "neon")]
pub fn vpadal_s8(a: int16x4_t, b: int8x8_t) -> int16x4_t;

/// Signed Add and Accumulate Long Pairwise.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpadalq_s8)
#[target_feature(enable = "neon")]
pub fn vpadalq_s8(a: int16x8_t, b: int8x16_t) -> int16x8_t;

/// Signed Add and Accumulate Long Pairwise.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpadal_s16)
#[target_feature(enable = "neon")]
pub fn vpadal_s16(a: int32x2_t, b: int16x4_t) -> int32x2_t;

/// Signed Add and Accumulate Long Pairwise.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpadalq_s16)
#[target_feature(enable = "neon")]
pub fn vpadalq_s16(a: int32x4_t, b: int16x8_t) -> int32x4_t;

/// Signed Add and Accumulate Long Pairwise.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpadal_s32)
#[target_feature(enable = "neon")]
pub fn vpadal_s32(a: int64x1_t, b: int32x2_t) -> int64x1_t;

/// Signed Add and Accumulate Long Pairwise.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpadalq_s32)
#[target_feature(enable = "neon")]
pub fn vpadalq_s32(a: int64x2_t, b: int32x4_t) -> int64x2_t;

/// Unsigned Add and Accumulate Long Pairwise.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpadal_u8)
#[target_feature(enable = "neon")]
pub fn vpadal_u8(a: uint16x4_t, b: uint8x8_t) -> uint16x4_t;

/// Unsigned Add and Accumulate Long Pairwise.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpadalq_u8)
#[target_feature(enable = "neon")]
pub fn vpadalq_u8(a: uint16x8_t, b: uint8x16_t) -> uint16x8_t;
```

```rust
/// Unsigned Add and Accumulate Long Pairwise.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpadal_u16)
#[target_feature(enable = "neon")]
pub fn vpadal_u16(a: uint32x2_t, b: uint16x4_t) -> uint32x2_t;

/// Unsigned Add and Accumulate Long Pairwise.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpadalq_u16)
#[target_feature(enable = "neon")]
pub fn vpadalq_u16(a: uint32x4_t, b: uint16x8_t) -> uint32x4_t;

/// Unsigned Add and Accumulate Long Pairwise.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpadal_u32)
#[target_feature(enable = "neon")]
pub fn vpadal_u32(a: uint64x1_t, b: uint32x2_t) -> uint64x1_t;

/// Unsigned Add and Accumulate Long Pairwise.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vpadalq_u32)
#[target_feature(enable = "neon")]
pub fn vpadalq_u32(a: uint64x2_t, b: uint32x4_t) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L35071).
