# SVE: saturating increments by byte lanes with `svqincb` and `svqincb_pat`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svqincb`

```rust
/// Saturating increment by number of byte elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincb[_n_s32])
#[target_feature(enable = "sve")]
pub fn svqincb_n_s32<const IMM_FACTOR: i32>(op: i32) -> i32;

/// Saturating increment by number of byte elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincb[_n_s64])
#[target_feature(enable = "sve")]
pub fn svqincb_n_s64<const IMM_FACTOR: i32>(op: i64) -> i64;

/// Saturating increment by number of byte elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincb[_n_u32])
#[target_feature(enable = "sve")]
pub fn svqincb_n_u32<const IMM_FACTOR: i32>(op: u32) -> u32;

/// Saturating increment by number of byte elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincb[_n_u64])
#[target_feature(enable = "sve")]
pub fn svqincb_n_u64<const IMM_FACTOR: i32>(op: u64) -> u64;
```

## `svqincb_pat`

```rust
/// Saturating increment by number of byte elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincb_pat[_n_s32])
#[target_feature(enable = "sve")]
pub fn svqincb_pat_n_s32<const PATTERN: svpattern, const IMM_FACTOR: i32>(op: i32) -> i32;

/// Saturating increment by number of byte elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincb_pat[_n_s64])
#[target_feature(enable = "sve")]
pub fn svqincb_pat_n_s64<const PATTERN: svpattern, const IMM_FACTOR: i32>(op: i64) -> i64;

/// Saturating increment by number of byte elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincb_pat[_n_u32])
#[target_feature(enable = "sve")]
pub fn svqincb_pat_n_u32<const PATTERN: svpattern, const IMM_FACTOR: i32>(op: u32) -> u32;

/// Saturating increment by number of byte elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincb_pat[_n_u64])
#[target_feature(enable = "sve")]
pub fn svqincb_pat_n_u64<const PATTERN: svpattern, const IMM_FACTOR: i32>(op: u64) -> u64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L33002).
