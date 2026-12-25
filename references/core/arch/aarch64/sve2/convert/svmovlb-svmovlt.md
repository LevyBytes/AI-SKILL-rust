# SVE2: widening bottom and top elements with `svmovlb` and `svmovlt`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svmovlb`

```rust
/// Move long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmovlb[_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svmovlb_s16(op: svint8_t) -> svint16_t;

/// Move long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmovlb[_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svmovlb_s32(op: svint16_t) -> svint32_t;

/// Move long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmovlb[_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svmovlb_s64(op: svint32_t) -> svint64_t;

/// Move long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmovlb[_u16])
#[target_feature(enable = "sve,sve2")]
pub fn svmovlb_u16(op: svuint8_t) -> svuint16_t;

/// Move long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmovlb[_u32])
#[target_feature(enable = "sve,sve2")]
pub fn svmovlb_u32(op: svuint16_t) -> svuint32_t;

/// Move long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmovlb[_u64])
#[target_feature(enable = "sve,sve2")]
pub fn svmovlb_u64(op: svuint32_t) -> svuint64_t;
```

## `svmovlt`

```rust
/// Move long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmovlt[_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svmovlt_s16(op: svint8_t) -> svint16_t;

/// Move long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmovlt[_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svmovlt_s32(op: svint16_t) -> svint32_t;

/// Move long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmovlt[_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svmovlt_s64(op: svint32_t) -> svint64_t;

/// Move long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmovlt[_u16])
#[target_feature(enable = "sve,sve2")]
pub fn svmovlt_u16(op: svuint8_t) -> svuint16_t;

/// Move long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmovlt[_u32])
#[target_feature(enable = "sve,sve2")]
pub fn svmovlt_u32(op: svuint16_t) -> svuint32_t;

/// Move long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmovlt[_u64])
#[target_feature(enable = "sve,sve2")]
pub fn svmovlt_u64(op: svuint32_t) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L10062).
