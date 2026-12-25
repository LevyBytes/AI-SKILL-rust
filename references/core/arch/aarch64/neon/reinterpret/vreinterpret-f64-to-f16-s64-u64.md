# AArch64 NEON `vreinterpret` from `f64` to `f16`, `s64` and `u64`, and from `p64` to `s64` and `u64`: bit casts

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vreinterpret`

```rust
/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_f16_f64)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vreinterpret_f16_f64(a: float64x1_t) -> float16x4_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_f16_f64)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vreinterpretq_f16_f64(a: float64x2_t) -> float16x8_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_s64_f64)
#[target_feature(enable = "neon")]
pub fn vreinterpret_s64_f64(a: float64x1_t) -> int64x1_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_s64_f64)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_s64_f64(a: float64x2_t) -> int64x2_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_s64_p64)
#[target_feature(enable = "neon")]
pub fn vreinterpret_s64_p64(a: poly64x1_t) -> int64x1_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_s64_p64)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_s64_p64(a: poly64x2_t) -> int64x2_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_u64_f64)
#[target_feature(enable = "neon")]
pub fn vreinterpret_u64_f64(a: float64x1_t) -> uint64x1_t;
```

```rust
/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_u64_f64)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_u64_f64(a: float64x2_t) -> uint64x2_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpret_u64_p64)
#[target_feature(enable = "neon")]
pub fn vreinterpret_u64_p64(a: poly64x1_t) -> uint64x1_t;

/// Vector reinterpret cast operation
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vreinterpretq_u64_p64)
#[target_feature(enable = "neon")]
pub fn vreinterpretq_u64_p64(a: poly64x2_t) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L21216).
