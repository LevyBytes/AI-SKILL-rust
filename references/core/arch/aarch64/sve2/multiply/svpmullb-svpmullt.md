# SVE2: widening polynomial multiplication with `svpmullb` and `svpmullt`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svpmullb`

```rust
/// Polynomial multiply long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svpmullb[_u16])
#[target_feature(enable = "sve,sve2,sve2-aes")]
pub fn svpmullb_u16(op1: svuint8_t, op2: svuint8_t) -> svuint16_t;

/// Polynomial multiply long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svpmullb[_n_u16])
#[target_feature(enable = "sve,sve2,sve2-aes")]
pub fn svpmullb_n_u16(op1: svuint8_t, op2: u8) -> svuint16_t;

/// Polynomial multiply long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svpmullb[_u64])
#[target_feature(enable = "sve,sve2,sve2-aes")]
pub fn svpmullb_u64(op1: svuint32_t, op2: svuint32_t) -> svuint64_t;

/// Polynomial multiply long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svpmullb[_n_u64])
#[target_feature(enable = "sve,sve2,sve2-aes")]
pub fn svpmullb_n_u64(op1: svuint32_t, op2: u32) -> svuint64_t;
```

## `svpmullt`

```rust
/// Polynomial multiply long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svpmullt[_u16])
#[target_feature(enable = "sve,sve2,sve2-aes")]
pub fn svpmullt_u16(op1: svuint8_t, op2: svuint8_t) -> svuint16_t;

/// Polynomial multiply long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svpmullt[_n_u16])
#[target_feature(enable = "sve,sve2,sve2-aes")]
pub fn svpmullt_n_u16(op1: svuint8_t, op2: u8) -> svuint16_t;

/// Polynomial multiply long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svpmullt[_u64])
#[target_feature(enable = "sve,sve2,sve2-aes")]
pub fn svpmullt_u64(op1: svuint32_t, op2: svuint32_t) -> svuint64_t;

/// Polynomial multiply long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svpmullt[_n_u64])
#[target_feature(enable = "sve,sve2,sve2-aes")]
pub fn svpmullt_n_u64(op1: svuint32_t, op2: u32) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L11010).
