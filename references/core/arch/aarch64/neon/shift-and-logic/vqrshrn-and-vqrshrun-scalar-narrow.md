# AArch64 NEON `vqrshrnh_n`, `vqrshrns_n`, `vqrshrnd_n` and the `vqrshrun` forms: rounding narrowing shift of one scalar

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqrshrnd`

```rust
/// Unsigned saturating rounded shift right narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshrnd_n_u64)
#[target_feature(enable = "neon")]
pub fn vqrshrnd_n_u64(a: u64, const N: i32) -> u32;

/// Signed saturating rounded shift right narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshrnd_n_s64)
#[target_feature(enable = "neon")]
pub fn vqrshrnd_n_s64(a: i64, const N: i32) -> i32;
```

## `vqrshrnh`

```rust
/// Unsigned saturating rounded shift right narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshrnh_n_u16)
#[target_feature(enable = "neon")]
pub fn vqrshrnh_n_u16(a: u16, const N: i32) -> u8;

/// Signed saturating rounded shift right narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshrnh_n_s16)
#[target_feature(enable = "neon")]
pub fn vqrshrnh_n_s16(a: i16, const N: i32) -> i8;
```

## `vqrshrns`

```rust
/// Unsigned saturating rounded shift right narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshrns_n_u32)
#[target_feature(enable = "neon")]
pub fn vqrshrns_n_u32(a: u32, const N: i32) -> u16;

/// Signed saturating rounded shift right narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshrns_n_s32)
#[target_feature(enable = "neon")]
pub fn vqrshrns_n_s32(a: i32, const N: i32) -> i16;
```

## `vqrshrund`

```rust
/// Signed saturating rounded shift right unsigned narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshrund_n_s64)
#[target_feature(enable = "neon")]
pub fn vqrshrund_n_s64(a: i64, const N: i32) -> u32;
```

## `vqrshrunh`

```rust
/// Signed saturating rounded shift right unsigned narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshrunh_n_s16)
#[target_feature(enable = "neon")]
pub fn vqrshrunh_n_s16(a: i16, const N: i32) -> u8;
```

## `vqrshruns`

```rust
/// Signed saturating rounded shift right unsigned narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrshruns_n_s32)
#[target_feature(enable = "neon")]
pub fn vqrshruns_n_s32(a: i32, const N: i32) -> u16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L17837).
