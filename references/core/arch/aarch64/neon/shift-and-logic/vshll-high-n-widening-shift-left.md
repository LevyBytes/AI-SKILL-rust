# AArch64 NEON `vshll_high_n`: left shift of the upper half into wider lanes

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vshll_high`

```rust
/// Signed shift left long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshll_high_n_s8)
#[target_feature(enable = "neon")]
pub fn vshll_high_n_s8(a: int8x16_t, const N: i32) -> int16x8_t;

/// Signed shift left long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshll_high_n_s16)
#[target_feature(enable = "neon")]
pub fn vshll_high_n_s16(a: int16x8_t, const N: i32) -> int32x4_t;

/// Signed shift left long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshll_high_n_s32)
#[target_feature(enable = "neon")]
pub fn vshll_high_n_s32(a: int32x4_t, const N: i32) -> int64x2_t;

/// Signed shift left long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshll_high_n_u8)
#[target_feature(enable = "neon")]
pub fn vshll_high_n_u8(a: uint8x16_t, const N: i32) -> uint16x8_t;

/// Signed shift left long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshll_high_n_u16)
#[target_feature(enable = "neon")]
pub fn vshll_high_n_u16(a: uint16x8_t, const N: i32) -> uint32x4_t;

/// Signed shift left long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshll_high_n_u32)
#[target_feature(enable = "neon")]
pub fn vshll_high_n_u32(a: uint32x4_t, const N: i32) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L23282).
