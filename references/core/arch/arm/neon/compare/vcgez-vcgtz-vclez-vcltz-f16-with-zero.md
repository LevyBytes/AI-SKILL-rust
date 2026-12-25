# NEON `vcgez`, `vcgtz`, `vclez` and `vcltz` for `f16`: comparison with zero

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcgez`

```rust
/// Floating-point compare greater than or equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgez_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcgez_f16(a: float16x4_t) -> uint16x4_t;

/// Floating-point compare greater than or equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgezq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcgezq_f16(a: float16x8_t) -> uint16x8_t;
```

## `vcgtz`

```rust
/// Floating-point compare greater than zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgtz_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcgtz_f16(a: float16x4_t) -> uint16x4_t;

/// Floating-point compare greater than zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgtzq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcgtzq_f16(a: float16x8_t) -> uint16x8_t;
```

## `vclez`

```rust
/// Floating-point compare less than or equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclez_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vclez_f16(a: float16x4_t) -> uint16x4_t;

/// Floating-point compare less than or equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclezq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vclezq_f16(a: float16x8_t) -> uint16x8_t;
```

## `vcltz`

```rust
/// Floating-point compare less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcltz_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcltz_f16(a: float16x4_t) -> uint16x4_t;

/// Floating-point compare less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcltzq_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon,fp16")]
pub fn vcltzq_f16(a: float16x8_t) -> uint16x8_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L5903).
