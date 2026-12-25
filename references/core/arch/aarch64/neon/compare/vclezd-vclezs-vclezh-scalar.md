# AArch64 NEON `vclezd`, `vclezs_f32` and `vclezh_f16`: scalar at or below zero

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vclezd`

```rust
/// Floating-point compare less than or equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclezd_f64)
#[target_feature(enable = "neon")]
pub fn vclezd_f64(a: f64) -> u64;

/// Compare less than or equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclezd_s64)
#[target_feature(enable = "neon")]
pub fn vclezd_s64(a: i64) -> u64;
```

## `vclezs`

```rust
/// Floating-point compare less than or equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclezs_f32)
#[target_feature(enable = "neon")]
pub fn vclezs_f32(a: f32) -> u32;
```

## `vclezh`

```rust
/// Floating-point compare less than or equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclezh_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vclezh_f16(a: f16) -> u16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L2855).
