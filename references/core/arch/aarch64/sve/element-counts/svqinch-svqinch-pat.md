# SVE: saturating increments by halfword lanes with `svqinch` and `svqinch_pat`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svqinch`

```rust
/// Saturating increment by number of halfword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqinch[_n_s32])
#[target_feature(enable = "sve")]
pub fn svqinch_n_s32<const IMM_FACTOR: i32>(op: i32) -> i32;

/// Saturating increment by number of halfword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqinch[_n_s64])
#[target_feature(enable = "sve")]
pub fn svqinch_n_s64<const IMM_FACTOR: i32>(op: i64) -> i64;

/// Saturating increment by number of halfword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqinch[_n_u32])
#[target_feature(enable = "sve")]
pub fn svqinch_n_u32<const IMM_FACTOR: i32>(op: u32) -> u32;

/// Saturating increment by number of halfword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqinch[_n_u64])
#[target_feature(enable = "sve")]
pub fn svqinch_n_u64<const IMM_FACTOR: i32>(op: u64) -> u64;

/// Saturating increment by number of halfword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqinch[_s16])
#[target_feature(enable = "sve")]
pub fn svqinch_s16<const IMM_FACTOR: i32>(op: svint16_t) -> svint16_t;

/// Saturating increment by number of halfword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqinch[_u16])
#[target_feature(enable = "sve")]
pub fn svqinch_u16<const IMM_FACTOR: i32>(op: svuint16_t) -> svuint16_t;
```

## `svqinch_pat`

```rust
/// Saturating increment by number of halfword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqinch_pat[_n_s32])
#[target_feature(enable = "sve")]
pub fn svqinch_pat_n_s32<const PATTERN: svpattern, const IMM_FACTOR: i32>(op: i32) -> i32;

/// Saturating increment by number of halfword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqinch_pat[_n_s64])
#[target_feature(enable = "sve")]
pub fn svqinch_pat_n_s64<const PATTERN: svpattern, const IMM_FACTOR: i32>(op: i64) -> i64;

/// Saturating increment by number of halfword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqinch_pat[_n_u32])
#[target_feature(enable = "sve")]
pub fn svqinch_pat_n_u32<const PATTERN: svpattern, const IMM_FACTOR: i32>(op: u32) -> u32;

/// Saturating increment by number of halfword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqinch_pat[_n_u64])
#[target_feature(enable = "sve")]
pub fn svqinch_pat_n_u64<const PATTERN: svpattern, const IMM_FACTOR: i32>(op: u64) -> u64;

/// Saturating increment by number of halfword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqinch_pat[_s16])
#[target_feature(enable = "sve")]
pub fn svqinch_pat_s16<const PATTERN: svpattern, const IMM_FACTOR: i32>(
    op: svint16_t,
) -> svint16_t;

/// Saturating increment by number of halfword elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqinch_pat[_u16])
#[target_feature(enable = "sve")]
pub fn svqinch_pat_u16<const PATTERN: svpattern, const IMM_FACTOR: i32>(
    op: svuint16_t,
) -> svuint16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L33011).
