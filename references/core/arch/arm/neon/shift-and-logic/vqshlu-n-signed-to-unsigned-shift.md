# NEON `vqshlu_n` and `vqshluq_n`: saturating left shift from signed to unsigned

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqshlu`

```rust
/// Signed saturating shift left unsigned
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshlu_n_s8)
#[target_feature(enable = "neon")]
pub fn vqshlu_n_s8(a: int8x8_t, const N: i32) -> uint8x8_t;

/// Signed saturating shift left unsigned
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshluq_n_s8)
#[target_feature(enable = "neon")]
pub fn vqshluq_n_s8(a: int8x16_t, const N: i32) -> uint8x16_t;

/// Signed saturating shift left unsigned
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshlu_n_s16)
#[target_feature(enable = "neon")]
pub fn vqshlu_n_s16(a: int16x4_t, const N: i32) -> uint16x4_t;

/// Signed saturating shift left unsigned
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshluq_n_s16)
#[target_feature(enable = "neon")]
pub fn vqshluq_n_s16(a: int16x8_t, const N: i32) -> uint16x8_t;

/// Signed saturating shift left unsigned
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshlu_n_s32)
#[target_feature(enable = "neon")]
pub fn vqshlu_n_s32(a: int32x2_t, const N: i32) -> uint32x2_t;

/// Signed saturating shift left unsigned
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshluq_n_s32)
#[target_feature(enable = "neon")]
pub fn vqshluq_n_s32(a: int32x4_t, const N: i32) -> uint32x4_t;

/// Signed saturating shift left unsigned
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshlu_n_s64)
#[target_feature(enable = "neon")]
pub fn vqshlu_n_s64(a: int64x1_t, const N: i32) -> uint64x1_t;

/// Signed saturating shift left unsigned
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshluq_n_s64)
#[target_feature(enable = "neon")]
pub fn vqshluq_n_s64(a: int64x2_t, const N: i32) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L40865).
