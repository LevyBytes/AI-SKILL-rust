# AArch64 NEON `vtst` and `vtstq` for `s64`, `u64` and `p64`, and `vtstd`: testing for common bits

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vtst`

```rust
/// Signed compare bitwise Test bits nonzero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtst_s64)
#[target_feature(enable = "neon")]
pub fn vtst_s64(a: int64x1_t, b: int64x1_t) -> uint64x1_t;

/// Signed compare bitwise Test bits nonzero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtstq_s64)
#[target_feature(enable = "neon")]
pub fn vtstq_s64(a: int64x2_t, b: int64x2_t) -> uint64x2_t;

/// Signed compare bitwise Test bits nonzero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtst_p64)
#[target_feature(enable = "neon")]
pub fn vtst_p64(a: poly64x1_t, b: poly64x1_t) -> uint64x1_t;

/// Signed compare bitwise Test bits nonzero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtstq_p64)
#[target_feature(enable = "neon")]
pub fn vtstq_p64(a: poly64x2_t, b: poly64x2_t) -> uint64x2_t;

/// Unsigned compare bitwise Test bits nonzero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtst_u64)
#[target_feature(enable = "neon")]
pub fn vtst_u64(a: uint64x1_t, b: uint64x1_t) -> uint64x1_t;

/// Unsigned compare bitwise Test bits nonzero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtstq_u64)
#[target_feature(enable = "neon")]
pub fn vtstq_u64(a: uint64x2_t, b: uint64x2_t) -> uint64x2_t;
```

## `vtstd`

```rust
/// Compare bitwise test bits nonzero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtstd_s64)
#[target_feature(enable = "neon")]
pub fn vtstd_s64(a: i64, b: i64) -> u64;

/// Compare bitwise test bits nonzero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtstd_u64)
#[target_feature(enable = "neon")]
pub fn vtstd_u64(a: u64, b: u64) -> u64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L28057).
