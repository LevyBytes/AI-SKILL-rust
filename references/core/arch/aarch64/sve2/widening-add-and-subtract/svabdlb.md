# SVE2: long absolute difference of bottom elements with `svabdlb`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svabdlb`

```rust
/// Absolute difference long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svabdlb[_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svabdlb_s16(op1: svint8_t, op2: svint8_t) -> svint16_t;

/// Absolute difference long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svabdlb[_n_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svabdlb_n_s16(op1: svint8_t, op2: i8) -> svint16_t;

/// Absolute difference long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svabdlb[_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svabdlb_s32(op1: svint16_t, op2: svint16_t) -> svint32_t;

/// Absolute difference long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svabdlb[_n_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svabdlb_n_s32(op1: svint16_t, op2: i16) -> svint32_t;

/// Absolute difference long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svabdlb[_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svabdlb_s64(op1: svint32_t, op2: svint32_t) -> svint64_t;

/// Absolute difference long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svabdlb[_n_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svabdlb_n_s64(op1: svint32_t, op2: i32) -> svint64_t;

/// Absolute difference long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svabdlb[_u16])
#[target_feature(enable = "sve,sve2")]
pub fn svabdlb_u16(op1: svuint8_t, op2: svuint8_t) -> svuint16_t;

/// Absolute difference long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svabdlb[_n_u16])
#[target_feature(enable = "sve,sve2")]
pub fn svabdlb_n_u16(op1: svuint8_t, op2: u8) -> svuint16_t;
```

```rust
/// Absolute difference long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svabdlb[_u32])
#[target_feature(enable = "sve,sve2")]
pub fn svabdlb_u32(op1: svuint16_t, op2: svuint16_t) -> svuint32_t;

/// Absolute difference long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svabdlb[_n_u32])
#[target_feature(enable = "sve,sve2")]
pub fn svabdlb_n_u32(op1: svuint16_t, op2: u16) -> svuint32_t;

/// Absolute difference long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svabdlb[_u64])
#[target_feature(enable = "sve,sve2")]
pub fn svabdlb_u64(op1: svuint32_t, op2: svuint32_t) -> svuint64_t;

/// Absolute difference long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svabdlb[_n_u64])
#[target_feature(enable = "sve,sve2")]
pub fn svabdlb_n_u64(op1: svuint32_t, op2: u32) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L461).
