# NEON `vmmlaq_s32`, `vmmlaq_u32` and `vusmmlaq_s32`: 8-bit matrix multiply-accumulate

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmmla`

```rust
/// 8-bit integer matrix multiply-accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmmlaq_s32)
// Nightly-only: `stdarch_neon_i8mm`
#[target_feature(enable = "neon,i8mm")]
pub fn vmmlaq_s32(a: int32x4_t, b: int8x16_t, c: int8x16_t) -> int32x4_t;

/// 8-bit integer matrix multiply-accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmmlaq_u32)
// Nightly-only: `stdarch_neon_i8mm`
#[target_feature(enable = "neon,i8mm")]
pub fn vmmlaq_u32(a: uint32x4_t, b: uint8x16_t, c: uint8x16_t) -> uint32x4_t;
```

## `vusmmla`

```rust
/// Unsigned and signed 8-bit integer matrix multiply-accumulate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vusmmlaq_s32)
// Nightly-only: `stdarch_neon_i8mm`
#[target_feature(enable = "neon,i8mm")]
pub fn vusmmlaq_s32(a: int32x4_t, b: uint8x16_t, c: int8x16_t) -> int32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L31492).
