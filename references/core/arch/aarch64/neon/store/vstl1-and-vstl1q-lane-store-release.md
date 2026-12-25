# AArch64 NEON `vstl1_lane` and `vstl1q_lane`: store-release of one 64-bit lane

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vstl1`

```rust
/// Store-Release a single-element structure from one lane of one register.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vstl1_lane_f64)
/// ## Safety
///   * The pointer in `ptr` must satisfy the requirements of [`core::ptr::write`].
// Nightly-only: `stdarch_neon_feat_lrcpc3`
#[target_feature(enable = "neon,rcpc3")]
pub unsafe fn vstl1_lane_f64(ptr: *mut f64, val: float64x1_t, const LANE: i32);

/// Store-Release a single-element structure from one lane of one register.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vstl1_lane_u64)
/// ## Safety
///   * The pointer in `ptr` must satisfy the requirements of [`core::ptr::write`].
// Nightly-only: `stdarch_neon_feat_lrcpc3`
#[target_feature(enable = "neon,rcpc3")]
pub unsafe fn vstl1_lane_u64(ptr: *mut u64, val: uint64x1_t, const LANE: i32);

/// Store-Release a single-element structure from one lane of one register.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vstl1_lane_p64)
/// ## Safety
///   * The pointer in `ptr` must satisfy the requirements of [`core::ptr::write`].
// Nightly-only: `stdarch_neon_feat_lrcpc3`
#[target_feature(enable = "neon,rcpc3")]
pub unsafe fn vstl1_lane_p64(ptr: *mut u64, val: poly64x1_t, const LANE: i32);

/// Store-Release a single-element structure from one lane of one register.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vstl1_lane_s64)
/// ## Safety
///   * The pointer in `ptr` must satisfy the requirements of [`core::ptr::write`].
// Nightly-only: `stdarch_neon_feat_lrcpc3`
#[target_feature(enable = "neon,rcpc3")]
pub unsafe fn vstl1_lane_s64(ptr: *mut i64, val: int64x1_t, const LANE: i32);
```

## `vstl1q`

```rust
/// Store-Release a single-element structure from one lane of one register.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vstl1q_lane_f64)
/// ## Safety
///   * The pointer in `ptr` must satisfy the requirements of [`core::ptr::write`].
// Nightly-only: `stdarch_neon_feat_lrcpc3`
#[target_feature(enable = "neon,rcpc3")]
pub unsafe fn vstl1q_lane_f64(ptr: *mut f64, val: float64x2_t, const LANE: i32);

/// Store-Release a single-element structure from one lane of one register.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vstl1q_lane_u64)
/// ## Safety
///   * The pointer in `ptr` must satisfy the requirements of [`core::ptr::write`].
// Nightly-only: `stdarch_neon_feat_lrcpc3`
#[target_feature(enable = "neon,rcpc3")]
pub unsafe fn vstl1q_lane_u64(ptr: *mut u64, val: uint64x2_t, const LANE: i32);

/// Store-Release a single-element structure from one lane of one register.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vstl1q_lane_p64)
/// ## Safety
///   * The pointer in `ptr` must satisfy the requirements of [`core::ptr::write`].
// Nightly-only: `stdarch_neon_feat_lrcpc3`
#[target_feature(enable = "neon,rcpc3")]
pub unsafe fn vstl1q_lane_p64(ptr: *mut u64, val: poly64x2_t, const LANE: i32);

/// Store-Release a single-element structure from one lane of one register.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vstl1q_lane_s64)
/// ## Safety
///   * The pointer in `ptr` must satisfy the requirements of [`core::ptr::write`].
// Nightly-only: `stdarch_neon_feat_lrcpc3`
#[target_feature(enable = "neon,rcpc3")]
pub unsafe fn vstl1q_lane_s64(ptr: *mut i64, val: int64x2_t, const LANE: i32);
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L25843).
