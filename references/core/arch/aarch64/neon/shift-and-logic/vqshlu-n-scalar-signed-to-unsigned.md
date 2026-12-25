# AArch64 NEON `vqshlub_n`, `vqshluh_n`, `vqshlus_n` and `vqshlud_n`: saturating left shift of a signed scalar to unsigned

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqshlub`

```rust
/// Signed saturating shift left unsigned
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshlub_n_s8)
#[target_feature(enable = "neon")]
pub fn vqshlub_n_s8(a: i8, const N: i32) -> u8;
```

## `vqshlud`

```rust
/// Signed saturating shift left unsigned
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshlud_n_s64)
#[target_feature(enable = "neon")]
pub fn vqshlud_n_s64(a: i64, const N: i32) -> u64;
```

## `vqshluh`

```rust
/// Signed saturating shift left unsigned
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshluh_n_s16)
#[target_feature(enable = "neon")]
pub fn vqshluh_n_s16(a: i16, const N: i32) -> u16;
```

## `vqshlus`

```rust
/// Signed saturating shift left unsigned
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqshlus_n_s32)
#[target_feature(enable = "neon")]
pub fn vqshlus_n_s32(a: i32, const N: i32) -> u32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L18158).
