# SVE2: polynomial multiplication into element pairs with `svpmullb_pair` and `svpmullt_pair`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svpmullb_pair`

```rust
/// Polynomial multiply long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svpmullb_pair[_u8])
#[target_feature(enable = "sve,sve2,sve2-aes")]
pub fn svpmullb_pair_u8(op1: svuint8_t, op2: svuint8_t) -> svuint8_t;

/// Polynomial multiply long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svpmullb_pair[_n_u8])
#[target_feature(enable = "sve,sve2,sve2-aes")]
pub fn svpmullb_pair_n_u8(op1: svuint8_t, op2: u8) -> svuint8_t;

/// Polynomial multiply long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svpmullb_pair[_u32])
#[target_feature(enable = "sve,sve2,sve2-aes")]
pub fn svpmullb_pair_u32(op1: svuint32_t, op2: svuint32_t) -> svuint32_t;

/// Polynomial multiply long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svpmullb_pair[_n_u32])
#[target_feature(enable = "sve,sve2,sve2-aes")]
pub fn svpmullb_pair_n_u32(op1: svuint32_t, op2: u32) -> svuint32_t;

/// Polynomial multiply long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svpmullb_pair[_u64])
#[target_feature(enable = "sve,sve2,sve2-aes")]
pub fn svpmullb_pair_u64(op1: svuint64_t, op2: svuint64_t) -> svuint64_t;

/// Polynomial multiply long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svpmullb_pair[_n_u64])
#[target_feature(enable = "sve,sve2,sve2-aes")]
pub fn svpmullb_pair_n_u64(op1: svuint64_t, op2: u64) -> svuint64_t;
```

## `svpmullt_pair`

```rust
/// Polynomial multiply long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svpmullt_pair[_u8])
#[target_feature(enable = "sve,sve2,sve2-aes")]
pub fn svpmullt_pair_u8(op1: svuint8_t, op2: svuint8_t) -> svuint8_t;

/// Polynomial multiply long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svpmullt_pair[_n_u8])
#[target_feature(enable = "sve,sve2,sve2-aes")]
pub fn svpmullt_pair_n_u8(op1: svuint8_t, op2: u8) -> svuint8_t;

/// Polynomial multiply long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svpmullt_pair[_u32])
#[target_feature(enable = "sve,sve2,sve2-aes")]
pub fn svpmullt_pair_u32(op1: svuint32_t, op2: svuint32_t) -> svuint32_t;

/// Polynomial multiply long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svpmullt_pair[_n_u32])
#[target_feature(enable = "sve,sve2,sve2-aes")]
pub fn svpmullt_pair_n_u32(op1: svuint32_t, op2: u32) -> svuint32_t;

/// Polynomial multiply long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svpmullt_pair[_u64])
#[target_feature(enable = "sve,sve2,sve2-aes")]
pub fn svpmullt_pair_u64(op1: svuint64_t, op2: svuint64_t) -> svuint64_t;

/// Polynomial multiply long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svpmullt_pair[_n_u64])
#[target_feature(enable = "sve,sve2,sve2-aes")]
pub fn svpmullt_pair_n_u64(op1: svuint64_t, op2: u64) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L10935).
