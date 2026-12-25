# NEON `vqshl` and `vqshl_n` for `s64` and `u64`: saturating shift left

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqshl`, `vqshlq`, `vqshl_n` and `vqshlq_n` for `s64`

```rust
/// Signed saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshl_n_s64)
#[target_feature(enable = "neon")]
pub fn vqshl_n_s64(a: int64x1_t, const N: i32) -> int64x1_t;

/// Signed saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshlq_n_s64)
#[target_feature(enable = "neon")]
pub fn vqshlq_n_s64(a: int64x2_t, const N: i32) -> int64x2_t;

/// Signed saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshl_s64)
#[target_feature(enable = "neon")]
pub fn vqshl_s64(a: int64x1_t, b: int64x1_t) -> int64x1_t;

/// Signed saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshlq_s64)
#[target_feature(enable = "neon")]
pub fn vqshlq_s64(a: int64x2_t, b: int64x2_t) -> int64x2_t;
```

## `vqshl`, `vqshlq`, `vqshl_n` and `vqshlq_n` for `u64`

```rust
/// Unsigned saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshl_n_u64)
#[target_feature(enable = "neon")]
pub fn vqshl_n_u64(a: uint64x1_t, const N: i32) -> uint64x1_t;

/// Unsigned saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshlq_n_u64)
#[target_feature(enable = "neon")]
pub fn vqshlq_n_u64(a: uint64x2_t, const N: i32) -> uint64x2_t;

/// Unsigned saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshl_u64)
#[target_feature(enable = "neon")]
pub fn vqshl_u64(a: uint64x1_t, b: int64x1_t) -> uint64x1_t;

/// Unsigned saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshlq_u64)
#[target_feature(enable = "neon")]
pub fn vqshlq_u64(a: uint64x2_t, b: int64x2_t) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L40054).
