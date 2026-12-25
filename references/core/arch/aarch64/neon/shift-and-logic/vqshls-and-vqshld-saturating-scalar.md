# AArch64 NEON `vqshls`, `vqshld` and their `_n` forms: saturating left shift of 32- and 64-bit scalars

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqshld`

```rust
/// Signed saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshld_n_s64)
#[target_feature(enable = "neon")]
pub fn vqshld_n_s64(a: i64, const N: i32) -> i64;

/// Unsigned saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshld_n_u64)
#[target_feature(enable = "neon")]
pub fn vqshld_n_u64(a: u64, const N: i32) -> u64;

/// Signed saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshld_s64)
#[target_feature(enable = "neon")]
pub fn vqshld_s64(a: i64, b: i64) -> i64;

/// Unsigned saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshld_u64)
#[target_feature(enable = "neon")]
pub fn vqshld_u64(a: u64, b: i64) -> u64;
```

## `vqshls`

```rust
/// Signed saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshls_n_s32)
#[target_feature(enable = "neon")]
pub fn vqshls_n_s32(a: i32, const N: i32) -> i32;

/// Unsigned saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshls_n_u32)
#[target_feature(enable = "neon")]
pub fn vqshls_n_u32(a: u32, const N: i32) -> u32;

/// Signed saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshls_s32)
#[target_feature(enable = "neon")]
pub fn vqshls_s32(a: i32, b: i32) -> i32;

/// Unsigned saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshls_u32)
#[target_feature(enable = "neon")]
pub fn vqshls_u32(a: u32, b: i32) -> u32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L17989).
