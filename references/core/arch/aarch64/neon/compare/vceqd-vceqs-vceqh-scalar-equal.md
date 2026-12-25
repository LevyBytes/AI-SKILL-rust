# AArch64 NEON `vceqd`, `vceqs_f32` and `vceqh_f16`: equality of scalars

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vceqd`

```rust
/// Floating-point compare equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqd_f64)
#[target_feature(enable = "neon")]
pub fn vceqd_f64(a: f64, b: f64) -> u64;

/// Compare bitwise equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqd_s64)
#[target_feature(enable = "neon")]
pub fn vceqd_s64(a: i64, b: i64) -> u64;

/// Compare bitwise equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqd_u64)
#[target_feature(enable = "neon")]
pub fn vceqd_u64(a: u64, b: u64) -> u64;
```

## `vceqs`

```rust
/// Floating-point compare equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqs_f32)
#[target_feature(enable = "neon")]
pub fn vceqs_f32(a: f32, b: f32) -> u32;
```

## `vceqh`

```rust
/// Floating-point compare equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqh_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vceqh_f16(a: f16, b: f16) -> u16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L1767).
