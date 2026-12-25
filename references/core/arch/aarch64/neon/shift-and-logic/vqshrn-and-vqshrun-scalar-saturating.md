# AArch64 NEON `vqshrnh_n`, `vqshrns_n`, `vqshrnd_n` and the `vqshrun` forms: saturating narrowing shift of a scalar

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqshrnd`

```rust
/// Signed saturating shift right narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshrnd_n_s64)
#[target_feature(enable = "neon")]
pub fn vqshrnd_n_s64(a: i64, const N: i32) -> i32;

/// Unsigned saturating shift right narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshrnd_n_u64)
#[target_feature(enable = "neon")]
pub fn vqshrnd_n_u64(a: u64, const N: i32) -> u32;
```

## `vqshrnh`

```rust
/// Signed saturating shift right narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshrnh_n_s16)
#[target_feature(enable = "neon")]
pub fn vqshrnh_n_s16(a: i16, const N: i32) -> i8;

/// Unsigned saturating shift right narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshrnh_n_u16)
#[target_feature(enable = "neon")]
pub fn vqshrnh_n_u16(a: u16, const N: i32) -> u8;
```

## `vqshrns`

```rust
/// Signed saturating shift right narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshrns_n_s32)
#[target_feature(enable = "neon")]
pub fn vqshrns_n_s32(a: i32, const N: i32) -> i16;

/// Unsigned saturating shift right narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshrns_n_u32)
#[target_feature(enable = "neon")]
pub fn vqshrns_n_u32(a: u32, const N: i32) -> u16;
```

## `vqshrund`

```rust
/// Signed saturating shift right unsigned narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshrund_n_s64)
#[target_feature(enable = "neon")]
pub fn vqshrund_n_s64(a: i64, const N: i32) -> u32;
```

## `vqshrunh`

```rust
/// Signed saturating shift right unsigned narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshrunh_n_s16)
#[target_feature(enable = "neon")]
pub fn vqshrunh_n_s16(a: i16, const N: i32) -> u8;
```

## `vqshruns`

```rust
/// Signed saturating shift right unsigned narrow
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshruns_n_s32)
#[target_feature(enable = "neon")]
pub fn vqshruns_n_s32(a: i32, const N: i32) -> u16;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L18268).
