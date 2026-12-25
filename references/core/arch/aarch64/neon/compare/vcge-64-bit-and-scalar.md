# AArch64 NEON `vcge` and `vcgeq` for 64-bit lanes, `vcged`, `vcges` and `vcgeh`: greater than or equal

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcge`

```rust
/// Floating-point compare greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcge_f64)
#[target_feature(enable = "neon")]
pub fn vcge_f64(a: float64x1_t, b: float64x1_t) -> uint64x1_t;

/// Floating-point compare greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgeq_f64)
#[target_feature(enable = "neon")]
pub fn vcgeq_f64(a: float64x2_t, b: float64x2_t) -> uint64x2_t;

/// Compare signed greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcge_s64)
#[target_feature(enable = "neon")]
pub fn vcge_s64(a: int64x1_t, b: int64x1_t) -> uint64x1_t;

/// Compare signed greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgeq_s64)
#[target_feature(enable = "neon")]
pub fn vcgeq_s64(a: int64x2_t, b: int64x2_t) -> uint64x2_t;

/// Compare unsigned greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcge_u64)
#[target_feature(enable = "neon")]
pub fn vcge_u64(a: uint64x1_t, b: uint64x1_t) -> uint64x1_t;

/// Compare unsigned greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgeq_u64)
#[target_feature(enable = "neon")]
pub fn vcgeq_u64(a: uint64x2_t, b: uint64x2_t) -> uint64x2_t;
```

## `vcged`

```rust
/// Floating-point compare greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcged_f64)
#[target_feature(enable = "neon")]
pub fn vcged_f64(a: f64, b: f64) -> u64;

/// Compare greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcged_s64)
#[target_feature(enable = "neon")]
pub fn vcged_s64(a: i64, b: i64) -> u64;

/// Compare greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcged_u64)
#[target_feature(enable = "neon")]
pub fn vcged_u64(a: u64, b: u64) -> u64;
```

## `vcges`

```rust
/// Floating-point compare greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcges_f32)
#[target_feature(enable = "neon")]
pub fn vcges_f32(a: f32, b: f32) -> u32;
```

## `vcgeh`

```rust
/// Floating-point compare greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgeh_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcgeh_f16(a: f16, b: f16) -> u16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L2121).
