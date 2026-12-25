# AArch64 NEON `vldap1_lane`: load-acquire (RCpc) into a D register

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vldap1`

```rust
/// Load-acquire RCpc one single-element structure to one lane of one register
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vldap1_lane_s64)
/// ## Safety
///   * Neon intrinsic unsafe
// Nightly-only: `stdarch_neon_feat_lrcpc3`
#[target_feature(enable = "neon,rcpc3")]
pub unsafe fn vldap1_lane_s64(
    ptr: *const i64,
    src: int64x1_t,
    const LANE: i32,
) -> int64x1_t;

/// Load-acquire RCpc one single-element structure to one lane of one register
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vldap1_lane_u64)
/// ## Safety
///   * Neon intrinsic unsafe
// Nightly-only: `stdarch_neon_feat_lrcpc3`
#[target_feature(enable = "neon,rcpc3")]
pub unsafe fn vldap1_lane_u64(
    ptr: *const u64,
    src: uint64x1_t,
    const LANE: i32,
) -> uint64x1_t;

/// Load-acquire RCpc one single-element structure to one lane of one register
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vldap1_lane_p64)
/// ## Safety
///   * Neon intrinsic unsafe
// Nightly-only: `stdarch_neon_feat_lrcpc3`
#[target_feature(enable = "neon,rcpc3")]
pub unsafe fn vldap1_lane_p64(
    ptr: *const u64,
    src: poly64x1_t,
    const LANE: i32,
) -> poly64x1_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L11315).
