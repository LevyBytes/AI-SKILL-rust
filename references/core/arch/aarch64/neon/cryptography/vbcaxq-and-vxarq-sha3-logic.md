# AArch64 NEON `vbcaxq` and `vxarq_u64`: bit clear and exclusive OR, exclusive OR and rotate

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vbcax`

```rust
/// Bit clear and exclusive OR
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vbcaxq_s8)
// Stable since 1.79.0
#[target_feature(enable = "neon,sha3")]
pub fn vbcaxq_s8(a: int8x16_t, b: int8x16_t, c: int8x16_t) -> int8x16_t;

/// Bit clear and exclusive OR
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vbcaxq_s16)
// Stable since 1.79.0
#[target_feature(enable = "neon,sha3")]
pub fn vbcaxq_s16(a: int16x8_t, b: int16x8_t, c: int16x8_t) -> int16x8_t;

/// Bit clear and exclusive OR
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vbcaxq_s32)
// Stable since 1.79.0
#[target_feature(enable = "neon,sha3")]
pub fn vbcaxq_s32(a: int32x4_t, b: int32x4_t, c: int32x4_t) -> int32x4_t;

/// Bit clear and exclusive OR
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vbcaxq_s64)
// Stable since 1.79.0
#[target_feature(enable = "neon,sha3")]
pub fn vbcaxq_s64(a: int64x2_t, b: int64x2_t, c: int64x2_t) -> int64x2_t;

/// Bit clear and exclusive OR
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vbcaxq_u8)
// Stable since 1.79.0
#[target_feature(enable = "neon,sha3")]
pub fn vbcaxq_u8(a: uint8x16_t, b: uint8x16_t, c: uint8x16_t) -> uint8x16_t;

/// Bit clear and exclusive OR
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vbcaxq_u16)
// Stable since 1.79.0
#[target_feature(enable = "neon,sha3")]
pub fn vbcaxq_u16(a: uint16x8_t, b: uint16x8_t, c: uint16x8_t) -> uint16x8_t;
```

```rust
/// Bit clear and exclusive OR
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vbcaxq_u32)
// Stable since 1.79.0
#[target_feature(enable = "neon,sha3")]
pub fn vbcaxq_u32(a: uint32x4_t, b: uint32x4_t, c: uint32x4_t) -> uint32x4_t;

/// Bit clear and exclusive OR
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vbcaxq_u64)
// Stable since 1.79.0
#[target_feature(enable = "neon,sha3")]
pub fn vbcaxq_u64(a: uint64x2_t, b: uint64x2_t, c: uint64x2_t) -> uint64x2_t;
```

## `vxar`

```rust
/// Exclusive OR and rotate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vxarq_u64)
// Stable since 1.79.0
#[target_feature(enable = "neon,sha3")]
pub fn vxarq_u64(a: uint64x2_t, b: uint64x2_t, const IMM6: i32) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L907).
