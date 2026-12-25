# AArch64 NEON `vrecpxd_f64`, `vrecpxs_f32` and `vrecpxh_f16`: reciprocal exponent

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vrecpxd`

```rust
/// Floating-point reciprocal exponent
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrecpxd_f64)
#[target_feature(enable = "neon")]
pub fn vrecpxd_f64(a: f64) -> f64;
```

## `vrecpxs`

```rust
/// Floating-point reciprocal exponent
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrecpxs_f32)
#[target_feature(enable = "neon")]
pub fn vrecpxs_f32(a: f32) -> f32;
```

## `vrecpxh`

```rust
/// Floating-point reciprocal exponent
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrecpxh_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vrecpxh_f16(a: f16) -> f16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L21146).
