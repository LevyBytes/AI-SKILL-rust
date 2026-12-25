# AArch64 NEON `vsqaddb`, `vsqaddh`, `vsqadds` and `vsqaddd`: saturating sum of an unsigned and a signed scalar

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vsqaddb`

```rust
/// Unsigned saturating accumulate of signed value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsqaddb_u8)
#[target_feature(enable = "neon")]
pub fn vsqaddb_u8(a: u8, b: i8) -> u8;
```

## `vsqaddh`

```rust
/// Unsigned saturating accumulate of signed value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsqaddh_u16)
#[target_feature(enable = "neon")]
pub fn vsqaddh_u16(a: u16, b: i16) -> u16;
```

## `vsqadds`

```rust
/// Unsigned saturating accumulate of signed value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsqadds_u32)
#[target_feature(enable = "neon")]
pub fn vsqadds_u32(a: u32, b: i32) -> u32;
```

## `vsqaddd`

```rust
/// Unsigned saturating accumulate of signed value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsqaddd_u64)
#[target_feature(enable = "neon")]
pub fn vsqaddd_u64(a: u64, b: i64) -> u64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L24241).
