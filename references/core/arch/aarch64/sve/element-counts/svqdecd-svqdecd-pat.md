# SVE: saturating decrements by doubleword lanes with `svqdecd` and `svqdecd_pat`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svqdecd`

```rust
/// Saturating decrement by number of doubleword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdecd[_n_s32])
#[target_feature(enable = "sve")]
pub fn svqdecd_n_s32<const IMM_FACTOR: i32>(op: i32) -> i32;

/// Saturating decrement by number of doubleword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdecd[_n_s64])
#[target_feature(enable = "sve")]
pub fn svqdecd_n_s64<const IMM_FACTOR: i32>(op: i64) -> i64;

/// Saturating decrement by number of doubleword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdecd[_n_u32])
#[target_feature(enable = "sve")]
pub fn svqdecd_n_u32<const IMM_FACTOR: i32>(op: u32) -> u32;

/// Saturating decrement by number of doubleword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdecd[_n_u64])
#[target_feature(enable = "sve")]
pub fn svqdecd_n_u64<const IMM_FACTOR: i32>(op: u64) -> u64;

/// Saturating decrement by number of doubleword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdecd[_s64])
#[target_feature(enable = "sve")]
pub fn svqdecd_s64<const IMM_FACTOR: i32>(op: svint64_t) -> svint64_t;

/// Saturating decrement by number of doubleword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdecd[_u64])
#[target_feature(enable = "sve")]
pub fn svqdecd_u64<const IMM_FACTOR: i32>(op: svuint64_t) -> svuint64_t;
```

## `svqdecd_pat`

```rust
/// Saturating decrement by number of doubleword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdecd_pat[_n_s32])
#[target_feature(enable = "sve")]
pub fn svqdecd_pat_n_s32<const PATTERN: svpattern, const IMM_FACTOR: i32>(op: i32) -> i32;

/// Saturating decrement by number of doubleword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdecd_pat[_n_s64])
#[target_feature(enable = "sve")]
pub fn svqdecd_pat_n_s64<const PATTERN: svpattern, const IMM_FACTOR: i32>(op: i64) -> i64;

/// Saturating decrement by number of doubleword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdecd_pat[_n_u32])
#[target_feature(enable = "sve")]
pub fn svqdecd_pat_n_u32<const PATTERN: svpattern, const IMM_FACTOR: i32>(op: u32) -> u32;

/// Saturating decrement by number of doubleword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdecd_pat[_n_u64])
#[target_feature(enable = "sve")]
pub fn svqdecd_pat_n_u64<const PATTERN: svpattern, const IMM_FACTOR: i32>(op: u64) -> u64;

/// Saturating decrement by number of doubleword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdecd_pat[_s64])
#[target_feature(enable = "sve")]
pub fn svqdecd_pat_s64<const PATTERN: svpattern, const IMM_FACTOR: i32>(
    op: svint64_t,
) -> svint64_t;

/// Saturating decrement by number of doubleword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqdecd_pat[_u64])
#[target_feature(enable = "sve")]
pub fn svqdecd_pat_u64<const PATTERN: svpattern, const IMM_FACTOR: i32>(
    op: svuint64_t,
) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L32177).
