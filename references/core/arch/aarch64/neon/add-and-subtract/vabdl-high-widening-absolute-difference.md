# AArch64 NEON `vabdl_high`: absolute difference of the upper halves

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vabdl_high`

```rust
/// Signed Absolute difference Long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabdl_high_s8)
#[target_feature(enable = "neon")]
pub fn vabdl_high_s8(a: int8x16_t, b: int8x16_t) -> int16x8_t;

/// Signed Absolute difference Long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabdl_high_s16)
#[target_feature(enable = "neon")]
pub fn vabdl_high_s16(a: int16x8_t, b: int16x8_t) -> int32x4_t;

/// Signed Absolute difference Long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabdl_high_s32)
#[target_feature(enable = "neon")]
pub fn vabdl_high_s32(a: int32x4_t, b: int32x4_t) -> int64x2_t;

/// Unsigned Absolute difference Long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabdl_high_u8)
#[target_feature(enable = "neon")]
pub fn vabdl_high_u8(a: uint8x16_t, b: uint8x16_t) -> uint16x8_t;

/// Unsigned Absolute difference Long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabdl_high_u16)
#[target_feature(enable = "neon")]
pub fn vabdl_high_u16(a: uint16x8_t, b: uint16x8_t) -> uint32x4_t;

/// Unsigned Absolute difference Long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabdl_high_u32)
#[target_feature(enable = "neon")]
pub fn vabdl_high_u32(a: uint32x4_t, b: uint32x4_t) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L228).
