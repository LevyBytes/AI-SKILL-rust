# NEON `vmul` and `vmul_n` for signed integers: multiply

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmul`

```rust
/// Vector multiply by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmul_n_s16)
#[target_feature(enable = "neon")]
pub fn vmul_n_s16(a: int16x4_t, b: i16) -> int16x4_t;

/// Vector multiply by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulq_n_s16)
#[target_feature(enable = "neon")]
pub fn vmulq_n_s16(a: int16x8_t, b: i16) -> int16x8_t;

/// Vector multiply by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmul_n_s32)
#[target_feature(enable = "neon")]
pub fn vmul_n_s32(a: int32x2_t, b: i32) -> int32x2_t;

/// Vector multiply by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulq_n_s32)
#[target_feature(enable = "neon")]
pub fn vmulq_n_s32(a: int32x4_t, b: i32) -> int32x4_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmul_s16)
#[target_feature(enable = "neon")]
pub fn vmul_s16(a: int16x4_t, b: int16x4_t) -> int16x4_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulq_s16)
#[target_feature(enable = "neon")]
pub fn vmulq_s16(a: int16x8_t, b: int16x8_t) -> int16x8_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmul_s32)
#[target_feature(enable = "neon")]
pub fn vmul_s32(a: int32x2_t, b: int32x2_t) -> int32x2_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulq_s32)
#[target_feature(enable = "neon")]
pub fn vmulq_s32(a: int32x4_t, b: int32x4_t) -> int32x4_t;
```

```rust
/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmul_s8)
#[target_feature(enable = "neon")]
pub fn vmul_s8(a: int8x8_t, b: int8x8_t) -> int8x8_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulq_s8)
#[target_feature(enable = "neon")]
pub fn vmulq_s8(a: int8x16_t, b: int8x16_t) -> int8x16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L32962).
