# SVE2: saturating narrowing with `svqxtnb` and `svqxtnt`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svqxtnb`

```rust
/// Saturating extract narrow (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqxtnb[_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svqxtnb_s16(op: svint16_t) -> svint8_t;

/// Saturating extract narrow (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqxtnb[_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svqxtnb_s32(op: svint32_t) -> svint16_t;

/// Saturating extract narrow (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqxtnb[_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svqxtnb_s64(op: svint64_t) -> svint32_t;

/// Saturating extract narrow (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqxtnb[_u16])
#[target_feature(enable = "sve,sve2")]
pub fn svqxtnb_u16(op: svuint16_t) -> svuint8_t;

/// Saturating extract narrow (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqxtnb[_u32])
#[target_feature(enable = "sve,sve2")]
pub fn svqxtnb_u32(op: svuint32_t) -> svuint16_t;

/// Saturating extract narrow (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqxtnb[_u64])
#[target_feature(enable = "sve,sve2")]
pub fn svqxtnb_u64(op: svuint64_t) -> svuint32_t;
```

## `svqxtnt`

```rust
/// Saturating extract narrow (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqxtnt[_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svqxtnt_s16(even: svint8_t, op: svint16_t) -> svint8_t;

/// Saturating extract narrow (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqxtnt[_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svqxtnt_s32(even: svint16_t, op: svint32_t) -> svint16_t;

/// Saturating extract narrow (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqxtnt[_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svqxtnt_s64(even: svint32_t, op: svint64_t) -> svint32_t;

/// Saturating extract narrow (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqxtnt[_u16])
#[target_feature(enable = "sve,sve2")]
pub fn svqxtnt_u16(even: svuint8_t, op: svuint16_t) -> svuint8_t;

/// Saturating extract narrow (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqxtnt[_u32])
#[target_feature(enable = "sve,sve2")]
pub fn svqxtnt_u32(even: svuint16_t, op: svuint32_t) -> svuint16_t;

/// Saturating extract narrow (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqxtnt[_u64])
#[target_feature(enable = "sve,sve2")]
pub fn svqxtnt_u64(even: svuint32_t, op: svuint64_t) -> svuint32_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L16239).
