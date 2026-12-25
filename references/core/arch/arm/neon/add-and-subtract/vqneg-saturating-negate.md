# NEON `vqneg` and `vqnegq`: saturating negation

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqneg`

```rust
/// Signed saturating negate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqneg_s8)
#[target_feature(enable = "neon")]
pub fn vqneg_s8(a: int8x8_t) -> int8x8_t;

/// Signed saturating negate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqnegq_s8)
#[target_feature(enable = "neon")]
pub fn vqnegq_s8(a: int8x16_t) -> int8x16_t;

/// Signed saturating negate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqneg_s16)
#[target_feature(enable = "neon")]
pub fn vqneg_s16(a: int16x4_t) -> int16x4_t;

/// Signed saturating negate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqnegq_s16)
#[target_feature(enable = "neon")]
pub fn vqnegq_s16(a: int16x8_t) -> int16x8_t;

/// Signed saturating negate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqneg_s32)
#[target_feature(enable = "neon")]
pub fn vqneg_s32(a: int32x2_t) -> int32x2_t;

/// Signed saturating negate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqnegq_s32)
#[target_feature(enable = "neon")]
pub fn vqnegq_s32(a: int32x4_t) -> int32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L38570).
