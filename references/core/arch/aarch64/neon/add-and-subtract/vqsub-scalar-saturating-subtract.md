# AArch64 NEON `vqsubb`, `vqsubh`, `vqsubs` and `vqsubd`: saturating subtract of scalars

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqsubb`

```rust
/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqsubb_s8)
#[target_feature(enable = "neon")]
pub fn vqsubb_s8(a: i8, b: i8) -> i8;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqsubb_u8)
#[target_feature(enable = "neon")]
pub fn vqsubb_u8(a: u8, b: u8) -> u8;
```

## `vqsubh`

```rust
/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqsubh_s16)
#[target_feature(enable = "neon")]
pub fn vqsubh_s16(a: i16, b: i16) -> i16;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqsubh_u16)
#[target_feature(enable = "neon")]
pub fn vqsubh_u16(a: u16, b: u16) -> u16;
```

## `vqsubs`

```rust
/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqsubs_s32)
#[target_feature(enable = "neon")]
pub fn vqsubs_s32(a: i32, b: i32) -> i32;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqsubs_u32)
#[target_feature(enable = "neon")]
pub fn vqsubs_u32(a: u32, b: u32) -> u32;
```

## `vqsubd`

```rust
/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqsubd_s64)
#[target_feature(enable = "neon")]
pub fn vqsubd_s64(a: i64, b: i64) -> i64;

/// Saturating subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqsubd_u64)
#[target_feature(enable = "neon")]
pub fn vqsubd_u64(a: u64, b: u64) -> u64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L18413).
