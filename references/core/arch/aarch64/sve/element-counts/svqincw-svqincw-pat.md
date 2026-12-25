# SVE: saturating increments by word lanes with `svqincw` and `svqincw_pat`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svqincw`

```rust
/// Saturating increment by number of word elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincw[_n_s32])
#[target_feature(enable = "sve")]
pub fn svqincw_n_s32<const IMM_FACTOR: i32>(op: i32) -> i32;

/// Saturating increment by number of word elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincw[_n_s64])
#[target_feature(enable = "sve")]
pub fn svqincw_n_s64<const IMM_FACTOR: i32>(op: i64) -> i64;

/// Saturating increment by number of word elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincw[_n_u32])
#[target_feature(enable = "sve")]
pub fn svqincw_n_u32<const IMM_FACTOR: i32>(op: u32) -> u32;

/// Saturating increment by number of word elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincw[_n_u64])
#[target_feature(enable = "sve")]
pub fn svqincw_n_u64<const IMM_FACTOR: i32>(op: u64) -> u64;

/// Saturating increment by number of word elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincw[_s32])
#[target_feature(enable = "sve")]
pub fn svqincw_s32<const IMM_FACTOR: i32>(op: svint32_t) -> svint32_t;

/// Saturating increment by number of word elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincw[_u32])
#[target_feature(enable = "sve")]
pub fn svqincw_u32<const IMM_FACTOR: i32>(op: svuint32_t) -> svuint32_t;
```

## `svqincw_pat`

```rust
/// Saturating increment by number of word elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincw_pat[_n_s32])
#[target_feature(enable = "sve")]
pub fn svqincw_pat_n_s32<const PATTERN: svpattern, const IMM_FACTOR: i32>(op: i32) -> i32;

/// Saturating increment by number of word elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincw_pat[_n_s64])
#[target_feature(enable = "sve")]
pub fn svqincw_pat_n_s64<const PATTERN: svpattern, const IMM_FACTOR: i32>(op: i64) -> i64;

/// Saturating increment by number of word elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincw_pat[_n_u32])
#[target_feature(enable = "sve")]
pub fn svqincw_pat_n_u32<const PATTERN: svpattern, const IMM_FACTOR: i32>(op: u32) -> u32;

/// Saturating increment by number of word elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincw_pat[_n_u64])
#[target_feature(enable = "sve")]
pub fn svqincw_pat_n_u64<const PATTERN: svpattern, const IMM_FACTOR: i32>(op: u64) -> u64;

/// Saturating increment by number of word elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincw_pat[_s32])
#[target_feature(enable = "sve")]
pub fn svqincw_pat_s32<const PATTERN: svpattern, const IMM_FACTOR: i32>(
    op: svint32_t,
) -> svint32_t;

/// Saturating increment by number of word elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincw_pat[_u32])
#[target_feature(enable = "sve")]
pub fn svqincw_pat_u32<const PATTERN: svpattern, const IMM_FACTOR: i32>(
    op: svuint32_t,
) -> svuint32_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L33020).
