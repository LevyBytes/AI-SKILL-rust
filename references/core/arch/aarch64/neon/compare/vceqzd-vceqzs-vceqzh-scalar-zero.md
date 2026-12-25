# AArch64 NEON `vceqzd`, `vceqzs_f32` and `vceqzh_f16`: scalar equal to zero

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vceqzd`

```rust
/// Compare bitwise equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqzd_s64)
#[target_feature(enable = "neon")]
pub fn vceqzd_s64(a: i64) -> u64;

/// Compare bitwise equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqzd_u64)
#[target_feature(enable = "neon")]
pub fn vceqzd_u64(a: u64) -> u64;

/// Floating-point compare bitwise equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqzd_f64)
#[target_feature(enable = "neon")]
pub fn vceqzd_f64(a: f64) -> u64;
```

## `vceqzh`

```rust
/// Floating-point compare bitwise equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqzh_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vceqzh_f16(a: f16) -> u16;
```

## `vceqzs`

```rust
/// Floating-point compare bitwise equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqzs_f32)
#[target_feature(enable = "neon")]
pub fn vceqzs_f32(a: f32) -> u32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L2075).
