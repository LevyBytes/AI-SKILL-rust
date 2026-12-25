# NEON `vshll_n`: left shift into lanes of twice the width

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vshll`

```rust
/// Signed shift left long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshll_n_s16)
#[target_feature(enable = "neon")]
pub fn vshll_n_s16(a: int16x4_t, const N: i32) -> int32x4_t;

/// Signed shift left long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshll_n_s32)
#[target_feature(enable = "neon")]
pub fn vshll_n_s32(a: int32x2_t, const N: i32) -> int64x2_t;

/// Signed shift left long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshll_n_s8)
#[target_feature(enable = "neon")]
pub fn vshll_n_s8(a: int8x8_t, const N: i32) -> int16x8_t;

/// Signed shift left long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshll_n_u16)
#[target_feature(enable = "neon")]
pub fn vshll_n_u16(a: uint16x4_t, const N: i32) -> uint32x4_t;

/// Signed shift left long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshll_n_u32)
#[target_feature(enable = "neon")]
pub fn vshll_n_u32(a: uint32x2_t, const N: i32) -> uint64x2_t;

/// Signed shift left long
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshll_n_u8)
#[target_feature(enable = "neon")]
pub fn vshll_n_u8(a: uint8x8_t, const N: i32) -> uint16x8_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L56215).
