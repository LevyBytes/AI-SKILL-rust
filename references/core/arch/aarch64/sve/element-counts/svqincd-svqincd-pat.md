# SVE: saturating increments by doubleword lanes with `svqincd` and `svqincd_pat`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svqincd`

```rust
/// Saturating increment by number of doubleword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincd[_n_s32])
#[target_feature(enable = "sve")]
pub fn svqincd_n_s32<const IMM_FACTOR: i32>(op: i32) -> i32;

/// Saturating increment by number of doubleword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincd[_n_s64])
#[target_feature(enable = "sve")]
pub fn svqincd_n_s64<const IMM_FACTOR: i32>(op: i64) -> i64;

/// Saturating increment by number of doubleword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincd[_n_u32])
#[target_feature(enable = "sve")]
pub fn svqincd_n_u32<const IMM_FACTOR: i32>(op: u32) -> u32;

/// Saturating increment by number of doubleword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincd[_n_u64])
#[target_feature(enable = "sve")]
pub fn svqincd_n_u64<const IMM_FACTOR: i32>(op: u64) -> u64;

/// Saturating increment by number of doubleword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincd[_s64])
#[target_feature(enable = "sve")]
pub fn svqincd_s64<const IMM_FACTOR: i32>(op: svint64_t) -> svint64_t;

/// Saturating increment by number of doubleword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincd[_u64])
#[target_feature(enable = "sve")]
pub fn svqincd_u64<const IMM_FACTOR: i32>(op: svuint64_t) -> svuint64_t;
```

## `svqincd_pat`

```rust
/// Saturating increment by number of doubleword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincd_pat[_n_s32])
#[target_feature(enable = "sve")]
pub fn svqincd_pat_n_s32<const PATTERN: svpattern, const IMM_FACTOR: i32>(op: i32) -> i32;

/// Saturating increment by number of doubleword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincd_pat[_n_s64])
#[target_feature(enable = "sve")]
pub fn svqincd_pat_n_s64<const PATTERN: svpattern, const IMM_FACTOR: i32>(op: i64) -> i64;

/// Saturating increment by number of doubleword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincd_pat[_n_u32])
#[target_feature(enable = "sve")]
pub fn svqincd_pat_n_u32<const PATTERN: svpattern, const IMM_FACTOR: i32>(op: u32) -> u32;

/// Saturating increment by number of doubleword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincd_pat[_n_u64])
#[target_feature(enable = "sve")]
pub fn svqincd_pat_n_u64<const PATTERN: svpattern, const IMM_FACTOR: i32>(op: u64) -> u64;

/// Saturating increment by number of doubleword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincd_pat[_s64])
#[target_feature(enable = "sve")]
pub fn svqincd_pat_s64<const PATTERN: svpattern, const IMM_FACTOR: i32>(
    op: svint64_t,
) -> svint64_t;

/// Saturating increment by number of doubleword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincd_pat[_u64])
#[target_feature(enable = "sve")]
pub fn svqincd_pat_u64<const PATTERN: svpattern, const IMM_FACTOR: i32>(
    op: svuint64_t,
) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L33029).
