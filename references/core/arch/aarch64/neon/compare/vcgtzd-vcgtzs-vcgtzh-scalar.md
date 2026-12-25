# AArch64 NEON `vcgtzd`, `vcgtzs_f32` and `vcgtzh_f16`: scalar above zero

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcgtzd`

```rust
/// Floating-point compare greater than zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgtzd_f64)
#[target_feature(enable = "neon")]
pub fn vcgtzd_f64(a: f64) -> u64;

/// Compare signed greater than zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgtzd_s64)
#[target_feature(enable = "neon")]
pub fn vcgtzd_s64(a: i64) -> u64;
```

## `vcgtzs`

```rust
/// Floating-point compare greater than zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgtzs_f32)
#[target_feature(enable = "neon")]
pub fn vcgtzs_f32(a: f32) -> u32;
```

## `vcgtzh`

```rust
/// Floating-point compare greater than zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgtzh_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcgtzh_f16(a: f16) -> u16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L2598).
