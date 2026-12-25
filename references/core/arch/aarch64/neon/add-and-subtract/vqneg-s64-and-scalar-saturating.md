# AArch64 NEON `vqneg_s64`, `vqnegq_s64` and scalar `vqnegb`, `vqnegh`, `vqnegs` and `vqnegd`: saturating negation

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqneg`

```rust
/// Signed saturating negate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqneg_s64)
#[target_feature(enable = "neon")]
pub fn vqneg_s64(a: int64x1_t) -> int64x1_t;

/// Signed saturating negate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqnegq_s64)
#[target_feature(enable = "neon")]
pub fn vqnegq_s64(a: int64x2_t) -> int64x2_t;
```

## `vqnegb`

```rust
/// Signed saturating negate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqnegb_s8)
#[target_feature(enable = "neon")]
pub fn vqnegb_s8(a: i8) -> i8;
```

## `vqnegh`

```rust
/// Signed saturating negate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqnegh_s16)
#[target_feature(enable = "neon")]
pub fn vqnegh_s16(a: i16) -> i16;
```

## `vqnegs`

```rust
/// Signed saturating negate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqnegs_s32)
#[target_feature(enable = "neon")]
pub fn vqnegs_s32(a: i32) -> i32;
```

## `vqnegd`

```rust
/// Signed saturating negate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqnegd_s64)
#[target_feature(enable = "neon")]
pub fn vqnegd_s64(a: i64) -> i64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L17076).
