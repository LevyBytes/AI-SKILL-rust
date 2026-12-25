# NEON `vshrn_n`: right shift into half the width

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vshrn`

```rust
/// Shift right narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshrn_n_s16)
#[target_feature(enable = "neon")]
pub fn vshrn_n_s16(a: int16x8_t, const N: i32) -> int8x8_t;

/// Shift right narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshrn_n_s32)
#[target_feature(enable = "neon")]
pub fn vshrn_n_s32(a: int32x4_t, const N: i32) -> int16x4_t;

/// Shift right narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshrn_n_s64)
#[target_feature(enable = "neon")]
pub fn vshrn_n_s64(a: int64x2_t, const N: i32) -> int32x2_t;

/// Shift right narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshrn_n_u16)
#[target_feature(enable = "neon")]
pub fn vshrn_n_u16(a: uint16x8_t, const N: i32) -> uint8x8_t;

/// Shift right narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshrn_n_u32)
#[target_feature(enable = "neon")]
pub fn vshrn_n_u32(a: uint32x4_t, const N: i32) -> uint16x4_t;

/// Shift right narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshrn_n_u64)
#[target_feature(enable = "neon")]
pub fn vshrn_n_u64(a: uint64x2_t, const N: i32) -> uint32x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L56769).
