# AArch64 NEON `vqmovnh`, `vqmovns`, `vqmovnd`, `vqmovunh`, `vqmovuns` and `vqmovund`: saturating narrowing of a scalar

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqmovnd`

```rust
/// Saturating extract narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqmovnd_s64)
#[target_feature(enable = "neon")]
pub fn vqmovnd_s64(a: i64) -> i32;

/// Saturating extract narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqmovnd_u64)
#[target_feature(enable = "neon")]
pub fn vqmovnd_u64(a: u64) -> u32;
```

## `vqmovnh`

```rust
/// Saturating extract narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqmovnh_s16)
#[target_feature(enable = "neon")]
pub fn vqmovnh_s16(a: i16) -> i8;

/// Saturating extract narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqmovnh_u16)
#[target_feature(enable = "neon")]
pub fn vqmovnh_u16(a: u16) -> u8;
```

## `vqmovns`

```rust
/// Saturating extract narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqmovns_s32)
#[target_feature(enable = "neon")]
pub fn vqmovns_s32(a: i32) -> i16;

/// Saturating extract narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqmovns_u32)
#[target_feature(enable = "neon")]
pub fn vqmovns_u32(a: u32) -> u16;
```

## `vqmovunh`

```rust
/// Signed saturating extract unsigned narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqmovunh_s16)
#[target_feature(enable = "neon")]
pub fn vqmovunh_s16(a: i16) -> u8;
```

## `vqmovuns`

```rust
/// Signed saturating extract unsigned narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqmovuns_s32)
#[target_feature(enable = "neon")]
pub fn vqmovuns_s32(a: i32) -> u16;
```

## `vqmovund`

```rust
/// Signed saturating extract unsigned narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqmovund_s64)
#[target_feature(enable = "neon")]
pub fn vqmovund_s64(a: i64) -> u32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L16954).
