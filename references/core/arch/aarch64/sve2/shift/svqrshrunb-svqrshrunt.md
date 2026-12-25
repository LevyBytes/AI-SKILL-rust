# SVE2: saturating rounding narrowing right shift to unsigned with `svqrshrunb` and `svqrshrunt`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svqrshrunb`

```rust
/// Saturating rounding shift right unsigned narrow (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqrshrunb[_n_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svqrshrunb_n_s16<const IMM2: i32>(op1: svint16_t) -> svuint8_t;

/// Saturating rounding shift right unsigned narrow (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqrshrunb[_n_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svqrshrunb_n_s32<const IMM2: i32>(op1: svint32_t) -> svuint16_t;

/// Saturating rounding shift right unsigned narrow (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqrshrunb[_n_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svqrshrunb_n_s64<const IMM2: i32>(op1: svint64_t) -> svuint32_t;
```

## `svqrshrunt`

```rust
/// Saturating rounding shift right unsigned narrow (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqrshrunt[_n_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svqrshrunt_n_s16<const IMM2: i32>(even: svuint8_t, op1: svint16_t) -> svuint8_t;

/// Saturating rounding shift right unsigned narrow (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqrshrunt[_n_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svqrshrunt_n_s32<const IMM2: i32>(even: svuint16_t, op1: svint32_t) -> svuint16_t;

/// Saturating rounding shift right unsigned narrow (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqrshrunt[_n_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svqrshrunt_n_s64<const IMM2: i32>(even: svuint32_t, op1: svint64_t) -> svuint32_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L14311).
