# NEON `vabdl`: absolute difference into wider lanes

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vabdl`

```rust
/// Signed Absolute difference Long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabdl_s8)
#[target_feature(enable = "neon")]
pub fn vabdl_s8(a: int8x8_t, b: int8x8_t) -> int16x8_t;

/// Signed Absolute difference Long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabdl_s16)
#[target_feature(enable = "neon")]
pub fn vabdl_s16(a: int16x4_t, b: int16x4_t) -> int32x4_t;

/// Signed Absolute difference Long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabdl_s32)
#[target_feature(enable = "neon")]
pub fn vabdl_s32(a: int32x2_t, b: int32x2_t) -> int64x2_t;

/// Unsigned Absolute difference Long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabdl_u8)
#[target_feature(enable = "neon")]
pub fn vabdl_u8(a: uint8x8_t, b: uint8x8_t) -> uint16x8_t;

/// Unsigned Absolute difference Long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabdl_u16)
#[target_feature(enable = "neon")]
pub fn vabdl_u16(a: uint16x4_t, b: uint16x4_t) -> uint32x4_t;

/// Unsigned Absolute difference Long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabdl_u32)
#[target_feature(enable = "neon")]
pub fn vabdl_u32(a: uint32x2_t, b: uint32x2_t) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L1296).
