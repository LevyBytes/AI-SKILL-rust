# AArch64 NEON `vceq` and `vceqq` for `f64`, `s64`, `u64` and `p64`: equality

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vce`

```rust
/// Floating-point compare equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceq_f64)
#[target_feature(enable = "neon")]
pub fn vceq_f64(a: float64x1_t, b: float64x1_t) -> uint64x1_t;

/// Compare bitwise Equal (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceq_s64)
#[target_feature(enable = "neon")]
pub fn vceq_s64(a: int64x1_t, b: int64x1_t) -> uint64x1_t;

/// Compare bitwise Equal (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceq_u64)
#[target_feature(enable = "neon")]
pub fn vceq_u64(a: uint64x1_t, b: uint64x1_t) -> uint64x1_t;

/// Compare bitwise Equal (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceq_p64)
#[target_feature(enable = "neon")]
pub fn vceq_p64(a: poly64x1_t, b: poly64x1_t) -> uint64x1_t;
```

## `vceq`

```rust
/// Floating-point compare equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqq_f64)
#[target_feature(enable = "neon")]
pub fn vceqq_f64(a: float64x2_t, b: float64x2_t) -> uint64x2_t;

/// Compare bitwise Equal (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqq_s64)
#[target_feature(enable = "neon")]
pub fn vceqq_s64(a: int64x2_t, b: int64x2_t) -> uint64x2_t;

/// Compare bitwise Equal (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqq_u64)
#[target_feature(enable = "neon")]
pub fn vceqq_u64(a: uint64x2_t, b: uint64x2_t) -> uint64x2_t;

/// Compare bitwise Equal (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqq_p64)
#[target_feature(enable = "neon")]
pub fn vceqq_p64(a: poly64x2_t, b: poly64x2_t) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L1695).
