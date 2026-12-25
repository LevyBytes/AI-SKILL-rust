# SVE: saturating decrements by word lanes with `svqdecw` and `svqdecw_pat`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svqdecw`

```rust
/// Saturating decrement by number of word elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdecw[_n_s32])
#[target_feature(enable = "sve")]
pub fn svqdecw_n_s32<const IMM_FACTOR: i32>(op: i32) -> i32;

/// Saturating decrement by number of word elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdecw[_n_s64])
#[target_feature(enable = "sve")]
pub fn svqdecw_n_s64<const IMM_FACTOR: i32>(op: i64) -> i64;

/// Saturating decrement by number of word elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdecw[_n_u32])
#[target_feature(enable = "sve")]
pub fn svqdecw_n_u32<const IMM_FACTOR: i32>(op: u32) -> u32;

/// Saturating decrement by number of word elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdecw[_n_u64])
#[target_feature(enable = "sve")]
pub fn svqdecw_n_u64<const IMM_FACTOR: i32>(op: u64) -> u64;

/// Saturating decrement by number of word elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdecw[_s32])
#[target_feature(enable = "sve")]
pub fn svqdecw_s32<const IMM_FACTOR: i32>(op: svint32_t) -> svint32_t;

/// Saturating decrement by number of word elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdecw[_u32])
#[target_feature(enable = "sve")]
pub fn svqdecw_u32<const IMM_FACTOR: i32>(op: svuint32_t) -> svuint32_t;
```

## `svqdecw_pat`

```rust
/// Saturating decrement by number of word elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdecw_pat[_n_s32])
#[target_feature(enable = "sve")]
pub fn svqdecw_pat_n_s32<const PATTERN: svpattern, const IMM_FACTOR: i32>(op: i32) -> i32;

/// Saturating decrement by number of word elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdecw_pat[_n_s64])
#[target_feature(enable = "sve")]
pub fn svqdecw_pat_n_s64<const PATTERN: svpattern, const IMM_FACTOR: i32>(op: i64) -> i64;

/// Saturating decrement by number of word elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdecw_pat[_n_u32])
#[target_feature(enable = "sve")]
pub fn svqdecw_pat_n_u32<const PATTERN: svpattern, const IMM_FACTOR: i32>(op: u32) -> u32;

/// Saturating decrement by number of word elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdecw_pat[_n_u64])
#[target_feature(enable = "sve")]
pub fn svqdecw_pat_n_u64<const PATTERN: svpattern, const IMM_FACTOR: i32>(op: u64) -> u64;

/// Saturating decrement by number of word elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdecw_pat[_s32])
#[target_feature(enable = "sve")]
pub fn svqdecw_pat_s32<const PATTERN: svpattern, const IMM_FACTOR: i32>(
    op: svint32_t,
) -> svint32_t;

/// Saturating decrement by number of word elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdecw_pat[_u32])
#[target_feature(enable = "sve")]
pub fn svqdecw_pat_u32<const PATTERN: svpattern, const IMM_FACTOR: i32>(
    op: svuint32_t,
) -> svuint32_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L32168).
