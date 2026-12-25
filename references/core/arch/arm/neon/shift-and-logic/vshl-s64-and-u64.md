# NEON `vshl` and `vshl_n` for `s64` and `u64`: shift left

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vshl`, `vshlq`, `vshl_n` and `vshlq_n` for `s64`

```rust
/// Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshl_n_s64)
#[target_feature(enable = "neon")]
pub fn vshl_n_s64(a: int64x1_t, const N: i32) -> int64x1_t;

/// Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshlq_n_s64)
#[target_feature(enable = "neon")]
pub fn vshlq_n_s64(a: int64x2_t, const N: i32) -> int64x2_t;

/// Signed Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshl_s64)
#[target_feature(enable = "neon")]
pub fn vshl_s64(a: int64x1_t, b: int64x1_t) -> int64x1_t;

/// Signed Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshlq_s64)
#[target_feature(enable = "neon")]
pub fn vshlq_s64(a: int64x2_t, b: int64x2_t) -> int64x2_t;
```

## `vshl`, `vshlq`, `vshl_n` and `vshlq_n` for `u64`

```rust
/// Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshl_n_u64)
#[target_feature(enable = "neon")]
pub fn vshl_n_u64(a: uint64x1_t, const N: i32) -> uint64x1_t;

/// Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshlq_n_u64)
#[target_feature(enable = "neon")]
pub fn vshlq_n_u64(a: uint64x2_t, const N: i32) -> uint64x2_t;

/// Unsigned Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshl_u64)
#[target_feature(enable = "neon")]
pub fn vshl_u64(a: uint64x1_t, b: int64x1_t) -> uint64x1_t;

/// Unsigned Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshlq_u64)
#[target_feature(enable = "neon")]
pub fn vshlq_u64(a: uint64x2_t, b: int64x2_t) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L55521).
