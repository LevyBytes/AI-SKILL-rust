# AArch64 NEON `vshld`, `vshld_n`, `vshrd_n` and `vsrad_n`: shifting a 64-bit scalar

## `vshld_s64` and `vshld_u64`

```rust
/// Signed Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshld_s64)
#[target_feature(enable = "neon")]
pub fn vshld_s64(a: i64, b: i64) -> i64;

/// Unsigned Shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vshld_u64)
#[target_feature(enable = "neon")]
pub fn vshld_u64(a: u64, b: i64) -> u64;
```

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vshld_n_s64` and `vshld_n_u64`

```rust
/// Shift left
#[target_feature(enable = "neon")]
pub fn vshld_n_s64(a: i64, const N: i32) -> i64;

/// Shift left
#[target_feature(enable = "neon")]
pub fn vshld_n_u64(a: u64, const N: i32) -> u64;
```

AArch64 NEON lane and copy intrinsics, `std::arch::aarch64`. Stable since 1.59.0.

## `vshrd`

```rust
/// Signed shift right
#[target_feature(enable = "neon")]
pub fn vshrd_n_s64(a: i64, const N: i32) -> i64;

/// Unsigned shift right
#[target_feature(enable = "neon")]
pub fn vshrd_n_u64(a: u64, const N: i32) -> u64;
```

## `vsrad`

```rust
/// Signed shift right and accumulate
#[target_feature(enable = "neon")]
pub fn vsrad_n_s64(a: i64, b: i64, const N: i32) -> i64;

/// Unsigned shift right and accumulate
#[target_feature(enable = "neon")]
pub fn vsrad_n_u64(a: u64, b: u64, const N: i32) -> u64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L23263), [`neon`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/mod.rs).
