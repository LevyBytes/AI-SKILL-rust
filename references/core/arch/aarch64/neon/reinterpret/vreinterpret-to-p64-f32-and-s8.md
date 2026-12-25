# AArch64 NEON `vreinterpret` to `p64`, from `f64` and `p64` to `f32`, and from `f64` to `s8`: bit casts

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vreinterpret`

```rust
/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_p64_f64)
#[target_feature(enable = "neon")]
pub fn vreinterpret_p64_f64(a: float64x1_t) -> poly64x1_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p64_f64)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p64_f64(a: float64x2_t) -> poly64x2_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_p64_s64)
#[target_feature(enable = "neon")]
pub fn vreinterpret_p64_s64(a: int64x1_t) -> poly64x1_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p64_s64)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p64_s64(a: int64x2_t) -> poly64x2_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_p64_u64)
#[target_feature(enable = "neon")]
pub fn vreinterpret_p64_u64(a: uint64x1_t) -> poly64x1_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p64_u64)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p64_u64(a: uint64x2_t) -> poly64x2_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_p64_f32)
#[target_feature(enable = "neon")]
pub fn vreinterpret_p64_f32(a: float32x2_t) -> poly64x1_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_p64_f32)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_p64_f32(a: float32x4_t) -> poly64x2_t;
```

```rust
/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_f32_f64)
#[target_feature(enable = "neon")]
pub fn vreinterpret_f32_f64(a: float64x1_t) -> float32x2_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_f32_f64)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_f32_f64(a: float64x2_t) -> float32x4_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_f32_p64)
#[target_feature(enable = "neon")]
pub fn vreinterpret_f32_p64(a: poly64x1_t) -> float32x2_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_f32_p64)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_f32_p64(a: poly64x2_t) -> float32x4_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_s8_f64)
#[target_feature(enable = "neon")]
pub fn vreinterpret_s8_f64(a: float64x1_t) -> int8x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_s8_f64)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_s8_f64(a: float64x2_t) -> int8x16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L21253).
