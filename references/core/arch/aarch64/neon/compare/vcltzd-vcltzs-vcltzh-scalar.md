# AArch64 NEON `vcltzd`, `vcltzs_f32` and `vcltzh_f16`: scalar below zero

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcltzd`

```rust
/// Floating-point compare less than zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcltzd_f64)
#[target_feature(enable = "neon")]
pub fn vcltzd_f64(a: f64) -> u64;

/// Compare less than zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcltzd_s64)
#[target_feature(enable = "neon")]
pub fn vcltzd_s64(a: i64) -> u64;
```

## `vcltzs`

```rust
/// Floating-point compare less than zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcltzs_f32)
#[target_feature(enable = "neon")]
pub fn vcltzs_f32(a: f32) -> u32;
```

## `vcltzh`

```rust
/// Floating-point compare less than zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcltzh_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcltzh_f16(a: f16) -> u16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L3112).
