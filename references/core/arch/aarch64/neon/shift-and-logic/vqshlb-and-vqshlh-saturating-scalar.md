# AArch64 NEON `vqshlb`, `vqshlh` and their `_n` forms: saturating left shift of 8- and 16-bit scalars

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqshlb`

```rust
/// Signed saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshlb_n_s8)
#[target_feature(enable = "neon")]
pub fn vqshlb_n_s8(a: i8, const N: i32) -> i8;

/// Unsigned saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshlb_n_u8)
#[target_feature(enable = "neon")]
pub fn vqshlb_n_u8(a: u8, const N: i32) -> u8;

/// Signed saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshlb_s8)
#[target_feature(enable = "neon")]
pub fn vqshlb_s8(a: i8, b: i8) -> i8;

/// Unsigned saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshlb_u8)
#[target_feature(enable = "neon")]
pub fn vqshlb_u8(a: u8, b: i8) -> u8;
```

## `vqshlh`

```rust
/// Signed saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshlh_n_s16)
#[target_feature(enable = "neon")]
pub fn vqshlh_n_s16(a: i16, const N: i32) -> i16;

/// Unsigned saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshlh_n_u16)
#[target_feature(enable = "neon")]
pub fn vqshlh_n_u16(a: u16, const N: i32) -> u16;

/// Signed saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshlh_s16)
#[target_feature(enable = "neon")]
pub fn vqshlh_s16(a: i16, b: i16) -> i16;

/// Unsigned saturating shift left
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshlh_u16)
#[target_feature(enable = "neon")]
pub fn vqshlh_u16(a: u16, b: i16) -> u16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L17978).
