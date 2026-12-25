# AArch64 NEON `vcgezd`, `vcgezs_f32` and `vcgezh_f16`: scalar at or above zero

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcgezd`

```rust
/// Floating-point compare greater than or equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgezd_f64)
#[target_feature(enable = "neon")]
pub fn vcgezd_f64(a: f64) -> u64;

/// Compare signed greater than or equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgezd_s64)
#[target_feature(enable = "neon")]
pub fn vcgezd_s64(a: i64) -> u64;
```

## `vcgezs`

```rust
/// Floating-point compare greater than or equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgezs_f32)
#[target_feature(enable = "neon")]
pub fn vcgezs_f32(a: f32) -> u32;
```

## `vcgezh`

```rust
/// Floating-point compare greater than or equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgezh_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcgezh_f16(a: f16) -> u16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L2341).
