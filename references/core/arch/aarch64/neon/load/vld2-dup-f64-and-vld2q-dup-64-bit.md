# AArch64 NEON `vld2_dup_f64` and `vld2q_dup` for `f64`, `s64`, `u64` and `p64`: one pair to all lanes

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vld2_dup`

```rust
/// Load single 2-element structure and replicate to all lanes of two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld2_dup_f64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld2_dup_f64(a: *const f64) -> float64x1x2_t;
```

## `vld2q_dup`

```rust
/// Load single 2-element structure and replicate to all lanes of two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld2q_dup_f64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld2q_dup_f64(a: *const f64) -> float64x2x2_t;

/// Load single 2-element structure and replicate to all lanes of two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld2q_dup_s64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld2q_dup_s64(a: *const i64) -> int64x2x2_t;

/// Load single 2-element structure and replicate to all lanes of two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld2q_dup_p64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon,aes")]
pub unsafe fn vld2q_dup_p64(a: *const u64) -> poly64x2x2_t;

/// Load single 2-element structure and replicate to all lanes of two registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld2q_dup_u64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld2q_dup_u64(a: *const u64) -> uint64x2x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L10306).
