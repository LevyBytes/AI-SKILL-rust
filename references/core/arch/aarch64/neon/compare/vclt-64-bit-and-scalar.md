# AArch64 NEON `vclt` and `vcltq` for 64-bit lanes, `vcltd`, `vclts` and `vclth`: less than

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vclt`

```rust
/// Floating-point compare less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclt_f64)
#[target_feature(enable = "neon")]
pub fn vclt_f64(a: float64x1_t, b: float64x1_t) -> uint64x1_t;

/// Floating-point compare less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcltq_f64)
#[target_feature(enable = "neon")]
pub fn vcltq_f64(a: float64x2_t, b: float64x2_t) -> uint64x2_t;

/// Compare signed less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclt_s64)
#[target_feature(enable = "neon")]
pub fn vclt_s64(a: int64x1_t, b: int64x1_t) -> uint64x1_t;

/// Compare signed less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcltq_s64)
#[target_feature(enable = "neon")]
pub fn vcltq_s64(a: int64x2_t, b: int64x2_t) -> uint64x2_t;

/// Compare unsigned less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclt_u64)
#[target_feature(enable = "neon")]
pub fn vclt_u64(a: uint64x1_t, b: uint64x1_t) -> uint64x1_t;

/// Compare unsigned less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcltq_u64)
#[target_feature(enable = "neon")]
pub fn vcltq_u64(a: uint64x2_t, b: uint64x2_t) -> uint64x2_t;
```

## `vcltd`

```rust
/// Compare less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcltd_u64)
#[target_feature(enable = "neon")]
pub fn vcltd_u64(a: u64, b: u64) -> u64;

/// Compare less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcltd_s64)
#[target_feature(enable = "neon")]
pub fn vcltd_s64(a: i64, b: i64) -> u64;

/// Floating-point compare less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcltd_f64)
#[target_feature(enable = "neon")]
pub fn vcltd_f64(a: f64, b: f64) -> u64;
```

## `vclth`

```rust
/// Floating-point compare less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclth_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vclth_f16(a: f16, b: f16) -> u16;
```

## `vclts`

```rust
/// Floating-point compare less than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vclts_f32)
#[target_feature(enable = "neon")]
pub fn vclts_f32(a: f32, b: f32) -> u32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L2892).
