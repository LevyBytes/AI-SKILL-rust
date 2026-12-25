# SVE2: saturating narrowing from signed to unsigned with `svqxtunb` and `svqxtunt`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svqxtunb`

```rust
/// Saturating extract unsigned narrow (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqxtunb[_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svqxtunb_s16(op: svint16_t) -> svuint8_t;

/// Saturating extract unsigned narrow (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqxtunb[_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svqxtunb_s32(op: svint32_t) -> svuint16_t;

/// Saturating extract unsigned narrow (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqxtunb[_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svqxtunb_s64(op: svint64_t) -> svuint32_t;
```

## `svqxtunt`

```rust
/// Saturating extract unsigned narrow (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqxtunt[_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svqxtunt_s16(even: svuint8_t, op: svint16_t) -> svuint8_t;

/// Saturating extract unsigned narrow (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqxtunt[_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svqxtunt_s32(even: svuint16_t, op: svint32_t) -> svuint16_t;

/// Saturating extract unsigned narrow (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqxtunt[_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svqxtunt_s64(even: svuint32_t, op: svint64_t) -> svuint32_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L16395).
