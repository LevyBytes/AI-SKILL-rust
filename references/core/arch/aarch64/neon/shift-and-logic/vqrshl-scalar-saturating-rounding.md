# AArch64 NEON `vqrshlb`, `vqrshlh`, `vqrshls` and `vqrshld`: saturating rounding shift of a scalar

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqrshlb`

```rust
/// Signed saturating rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshlb_s8)
#[target_feature(enable = "neon")]
pub fn vqrshlb_s8(a: i8, b: i8) -> i8;

/// Unsigned signed saturating rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshlb_u8)
#[target_feature(enable = "neon")]
pub fn vqrshlb_u8(a: u8, b: i8) -> u8;
```

## `vqrshlh`

```rust
/// Signed saturating rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshlh_s16)
#[target_feature(enable = "neon")]
pub fn vqrshlh_s16(a: i16, b: i16) -> i16;

/// Unsigned signed saturating rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshlh_u16)
#[target_feature(enable = "neon")]
pub fn vqrshlh_u16(a: u16, b: i16) -> u16;
```

## `vqrshld`

```rust
/// Signed saturating rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshld_s64)
#[target_feature(enable = "neon")]
pub fn vqrshld_s64(a: i64, b: i64) -> i64;

/// Unsigned signed saturating rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshld_u64)
#[target_feature(enable = "neon")]
pub fn vqrshld_u64(a: u64, b: i64) -> u64;
```

## `vqrshls`

```rust
/// Signed saturating rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshls_s32)
#[target_feature(enable = "neon")]
pub fn vqrshls_s32(a: i32, b: i32) -> i32;

/// Unsigned signed saturating rounding shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshls_u32)
#[target_feature(enable = "neon")]
pub fn vqrshls_u32(a: u32, b: i32) -> u32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L17662).
