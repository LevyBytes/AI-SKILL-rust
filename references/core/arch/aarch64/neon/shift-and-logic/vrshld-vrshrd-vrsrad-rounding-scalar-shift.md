# AArch64 NEON `vrshld`, `vrshrd_n` and `vrsrad_n`: rounding shifts of a 64-bit scalar

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vrshld`

```rust
/// Signed rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrshld_s64)
#[target_feature(enable = "neon")]
pub fn vrshld_s64(a: i64, b: i64) -> i64;

/// Unsigned rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrshld_u64)
#[target_feature(enable = "neon")]
pub fn vrshld_u64(a: u64, b: i64) -> u64;
```

## `vrshrd`

```rust
/// Signed rounding shift right
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrshrd_n_s64)
#[target_feature(enable = "neon")]
pub fn vrshrd_n_s64(a: i64, const N: i32) -> i64;

/// Unsigned rounding shift right
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrshrd_n_u64)
#[target_feature(enable = "neon")]
pub fn vrshrd_n_u64(a: u64, const N: i32) -> u64;
```

## `vrsrad`

```rust
/// Signed rounding shift right and accumulate.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrsrad_n_s64)
#[target_feature(enable = "neon")]
pub fn vrsrad_n_s64(a: i64, b: i64, const N: i32) -> i64;

/// Unsigned rounding shift right and accumulate.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrsrad_n_u64)
#[target_feature(enable = "neon")]
pub fn vrsrad_n_u64(a: u64, b: u64, const N: i32) -> u64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L22559).
