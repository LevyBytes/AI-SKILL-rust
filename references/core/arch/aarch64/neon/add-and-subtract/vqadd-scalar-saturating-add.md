# AArch64 NEON `vqaddb`, `vqaddh`, `vqadds` and `vqaddd`: saturating add of scalars

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqaddb`

```rust
/// Saturating add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqaddb_s8)
#[target_feature(enable = "neon")]
pub fn vqaddb_s8(a: i8, b: i8) -> i8;

/// Saturating add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqaddb_u8)
#[target_feature(enable = "neon")]
pub fn vqaddb_u8(a: u8, b: u8) -> u8;
```

## `vqaddh`

```rust
/// Saturating add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqaddh_s16)
#[target_feature(enable = "neon")]
pub fn vqaddh_s16(a: i16, b: i16) -> i16;

/// Saturating add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqaddh_u16)
#[target_feature(enable = "neon")]
pub fn vqaddh_u16(a: u16, b: u16) -> u16;
```

## `vqadds`

```rust
/// Saturating add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqadds_s32)
#[target_feature(enable = "neon")]
pub fn vqadds_s32(a: i32, b: i32) -> i32;

/// Saturating add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqadds_u32)
#[target_feature(enable = "neon")]
pub fn vqadds_u32(a: u32, b: u32) -> u32;
```

## `vqaddd`

```rust
/// Saturating add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqaddd_s64)
#[target_feature(enable = "neon")]
pub fn vqaddd_s64(a: i64, b: i64) -> i64;

/// Saturating add
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqaddd_u64)
#[target_feature(enable = "neon")]
pub fn vqaddd_u64(a: u64, b: u64) -> u64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L16151).
