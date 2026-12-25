# AArch64 NEON `vcgt` and `vcgtq` for 64-bit lanes, `vcgtd`, `vcgts` and `vcgth`: greater than

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcgt`

```rust
/// Floating-point compare greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgt_f64)
#[target_feature(enable = "neon")]
pub fn vcgt_f64(a: float64x1_t, b: float64x1_t) -> uint64x1_t;

/// Floating-point compare greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgtq_f64)
#[target_feature(enable = "neon")]
pub fn vcgtq_f64(a: float64x2_t, b: float64x2_t) -> uint64x2_t;

/// Compare signed greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgt_s64)
#[target_feature(enable = "neon")]
pub fn vcgt_s64(a: int64x1_t, b: int64x1_t) -> uint64x1_t;

/// Compare signed greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgtq_s64)
#[target_feature(enable = "neon")]
pub fn vcgtq_s64(a: int64x2_t, b: int64x2_t) -> uint64x2_t;

/// Compare unsigned greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgt_u64)
#[target_feature(enable = "neon")]
pub fn vcgt_u64(a: uint64x1_t, b: uint64x1_t) -> uint64x1_t;

/// Compare unsigned greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgtq_u64)
#[target_feature(enable = "neon")]
pub fn vcgtq_u64(a: uint64x2_t, b: uint64x2_t) -> uint64x2_t;
```

## `vcgtd`

```rust
/// Floating-point compare greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgtd_f64)
#[target_feature(enable = "neon")]
pub fn vcgtd_f64(a: f64, b: f64) -> u64;

/// Compare greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgtd_s64)
#[target_feature(enable = "neon")]
pub fn vcgtd_s64(a: i64, b: i64) -> u64;

/// Compare greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgtd_u64)
#[target_feature(enable = "neon")]
pub fn vcgtd_u64(a: u64, b: u64) -> u64;
```

## `vcgts`

```rust
/// Floating-point compare greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgts_f32)
#[target_feature(enable = "neon")]
pub fn vcgts_f32(a: f32, b: f32) -> u32;
```

## `vcgth`

```rust
/// Floating-point compare greater than
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgth_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcgth_f16(a: f16, b: f16) -> u16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L2378).
