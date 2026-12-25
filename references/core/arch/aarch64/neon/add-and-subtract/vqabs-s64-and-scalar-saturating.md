# AArch64 NEON `vqabs_s64`, `vqabsq_s64` and scalar `vqabsb`, `vqabsh`, `vqabss` and `vqabsd`: saturating absolute value

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqabs`

```rust
/// Signed saturating Absolute value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqabs_s64)
#[target_feature(enable = "neon")]
pub fn vqabs_s64(a: int64x1_t) -> int64x1_t;

/// Signed saturating Absolute value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqabsq_s64)
#[target_feature(enable = "neon")]
pub fn vqabsq_s64(a: int64x2_t) -> int64x2_t;
```

## `vqabsb`

```rust
/// Signed saturating absolute value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqabsb_s8)
#[target_feature(enable = "neon")]
pub fn vqabsb_s8(a: i8) -> i8;
```

## `vqabsh`

```rust
/// Signed saturating absolute value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqabsh_s16)
#[target_feature(enable = "neon")]
pub fn vqabsh_s16(a: i16) -> i16;
```

## `vqabss`

```rust
/// Signed saturating absolute value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqabss_s32)
#[target_feature(enable = "neon")]
pub fn vqabss_s32(a: i32) -> i32;
```

## `vqabsd`

```rust
/// Signed saturating absolute value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqabsd_s64)
#[target_feature(enable = "neon")]
pub fn vqabsd_s64(a: i64) -> i64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L16069).
