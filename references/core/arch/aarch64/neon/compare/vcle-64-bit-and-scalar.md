# AArch64 NEON `vcle` and `vcleq` for 64-bit lanes, `vcled`, `vcles` and `vcleh`: less than or equal

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcle`

```rust
/// Floating-point compare less than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcle_f64)
#[target_feature(enable = "neon")]
pub fn vcle_f64(a: float64x1_t, b: float64x1_t) -> uint64x1_t;

/// Floating-point compare less than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcleq_f64)
#[target_feature(enable = "neon")]
pub fn vcleq_f64(a: float64x2_t, b: float64x2_t) -> uint64x2_t;

/// Compare signed less than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcle_s64)
#[target_feature(enable = "neon")]
pub fn vcle_s64(a: int64x1_t, b: int64x1_t) -> uint64x1_t;

/// Compare signed less than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcleq_s64)
#[target_feature(enable = "neon")]
pub fn vcleq_s64(a: int64x2_t, b: int64x2_t) -> uint64x2_t;

/// Compare unsigned less than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcle_u64)
#[target_feature(enable = "neon")]
pub fn vcle_u64(a: uint64x1_t, b: uint64x1_t) -> uint64x1_t;

/// Compare unsigned less than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcleq_u64)
#[target_feature(enable = "neon")]
pub fn vcleq_u64(a: uint64x2_t, b: uint64x2_t) -> uint64x2_t;
```

## `vcled`

```rust
/// Floating-point compare less than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcled_f64)
#[target_feature(enable = "neon")]
pub fn vcled_f64(a: f64, b: f64) -> u64;

/// Compare less than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcled_u64)
#[target_feature(enable = "neon")]
pub fn vcled_u64(a: u64, b: u64) -> u64;

/// Compare less than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcled_s64)
#[target_feature(enable = "neon")]
pub fn vcled_s64(a: i64, b: i64) -> u64;
```

## `vcles`

```rust
/// Floating-point compare less than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcles_f32)
#[target_feature(enable = "neon")]
pub fn vcles_f32(a: f32, b: f32) -> u32;
```

## `vcleh`

```rust
/// Floating-point compare less than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcleh_f16)
// Nightly-only: `stdarch_neon_f16`
#[target_feature(enable = "neon,fp16")]
pub fn vcleh_f16(a: f16, b: f16) -> u16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L2635).
