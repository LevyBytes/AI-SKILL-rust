# AArch64 NEON `vcalt_f64`, `vcaltq_f64`, `vcaltd`, `vcalts` and `vcalth`: magnitude less than

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcalt`

```rust
/// Floating-point absolute compare less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcalt_f64)
#[target_feature(enable = "neon")]
pub fn vcalt_f64(a: float64x1_t, b: float64x1_t) -> uint64x1_t;

/// Floating-point absolute compare less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcaltq_f64)
#[target_feature(enable = "neon")]
pub fn vcaltq_f64(a: float64x2_t, b: float64x2_t) -> uint64x2_t;
```

## `vcaltd`

```rust
/// Floating-point absolute compare less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcaltd_f64)
#[target_feature(enable = "neon")]
pub fn vcaltd_f64(a: f64, b: f64) -> u64;
```

## `vcalts`

```rust
/// Floating-point absolute compare less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcalts_f32)
#[target_feature(enable = "neon")]
pub fn vcalts_f32(a: f32, b: f32) -> u32;
```

## `vcalth`

```rust
/// Floating-point absolute compare less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcalth_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcalth_f16(a: f16, b: f16) -> u16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L1649).
