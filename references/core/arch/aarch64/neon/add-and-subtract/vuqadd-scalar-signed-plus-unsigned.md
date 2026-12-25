# AArch64 NEON `vuqaddb`, `vuqaddh`, `vuqadds` and `vuqaddd`: saturating sum of a signed and an unsigned scalar

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vuqaddb`

```rust
/// Signed saturating accumulate of unsigned value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vuqaddb_s8)
#[target_feature(enable = "neon")]
pub fn vuqaddb_s8(a: i8, b: u8) -> i8;
```

## `vuqaddh`

```rust
/// Signed saturating accumulate of unsigned value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vuqaddh_s16)
#[target_feature(enable = "neon")]
pub fn vuqaddh_s16(a: i16, b: u16) -> i16;
```

## `vuqadds`

```rust
/// Signed saturating accumulate of unsigned value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vuqadds_s32)
#[target_feature(enable = "neon")]
pub fn vuqadds_s32(a: i32, b: u32) -> i32;
```

## `vuqaddd`

```rust
/// Signed saturating accumulate of unsigned value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vuqaddd_s64)
#[target_feature(enable = "neon")]
pub fn vuqaddd_s64(a: i64, b: u64) -> i64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L28281).
