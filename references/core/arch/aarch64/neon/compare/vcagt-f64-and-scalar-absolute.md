# AArch64 NEON `vcagt_f64`, `vcagtq_f64`, `vcagtd`, `vcagts` and `vcagth`: magnitude greater than

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcagt`

```rust
/// Floating-point absolute compare greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcagt_f64)
#[target_feature(enable = "neon")]
pub fn vcagt_f64(a: float64x1_t, b: float64x1_t) -> uint64x1_t;

/// Floating-point absolute compare greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcagtq_f64)
#[target_feature(enable = "neon")]
pub fn vcagtq_f64(a: float64x2_t, b: float64x2_t) -> uint64x2_t;
```

## `vcagtd`

```rust
/// Floating-point absolute compare greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcagtd_f64)
#[target_feature(enable = "neon")]
pub fn vcagtd_f64(a: f64, b: f64) -> u64;
```

## `vcagts`

```rust
/// Floating-point absolute compare greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcagts_f32)
#[target_feature(enable = "neon")]
pub fn vcagts_f32(a: f32, b: f32) -> u32;
```

## `vcagth`

```rust
/// Floating-point absolute compare greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcagth_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcagth_f16(a: f16, b: f16) -> u16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L1522).
