# AArch64 NEON `vcage_f64`, `vcageq_f64`, `vcaged`, `vcages` and `vcageh`: magnitude greater than or equal

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcage`

```rust
/// Floating-point absolute compare greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcage_f64)
#[target_feature(enable = "neon")]
pub fn vcage_f64(a: float64x1_t, b: float64x1_t) -> uint64x1_t;

/// Floating-point absolute compare greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcageq_f64)
#[target_feature(enable = "neon")]
pub fn vcageq_f64(a: float64x2_t, b: float64x2_t) -> uint64x2_t;
```

## `vcaged`

```rust
/// Floating-point absolute compare greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcaged_f64)
#[target_feature(enable = "neon")]
pub fn vcaged_f64(a: f64, b: f64) -> u64;
```

## `vcages`

```rust
/// Floating-point absolute compare greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcages_f32)
#[target_feature(enable = "neon")]
pub fn vcages_f32(a: f32, b: f32) -> u32;
```

## `vcageh`

```rust
/// Floating-point absolute compare greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcageh_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcageh_f16(a: f16, b: f16) -> u16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L1441).
