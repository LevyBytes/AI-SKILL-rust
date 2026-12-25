# NEON `vmovn`: narrowing integer lanes to half the width

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmovn`

```rust
/// Vector narrow integer.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmovn_s16)
#[target_feature(enable = "neon")]
pub fn vmovn_s16(a: int16x8_t) -> int8x8_t;

/// Vector narrow integer.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmovn_s32)
#[target_feature(enable = "neon")]
pub fn vmovn_s32(a: int32x4_t) -> int16x4_t;

/// Vector narrow integer.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmovn_s64)
#[target_feature(enable = "neon")]
pub fn vmovn_s64(a: int64x2_t) -> int32x2_t;

/// Vector narrow integer.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmovn_u16)
#[target_feature(enable = "neon")]
pub fn vmovn_u16(a: uint16x8_t) -> uint8x8_t;

/// Vector narrow integer.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmovn_u32)
#[target_feature(enable = "neon")]
pub fn vmovn_u32(a: uint32x4_t) -> uint16x4_t;

/// Vector narrow integer.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmovn_u64)
#[target_feature(enable = "neon")]
pub fn vmovn_u64(a: uint64x2_t) -> uint32x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L32170).
