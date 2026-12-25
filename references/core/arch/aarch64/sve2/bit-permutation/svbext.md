# SVE2: extracting masked bits with `svbext`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svbext`

```rust
/// Gather lower bits from positions selected by bitmask
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svbext[_u8])
#[target_feature(enable = "sve,sve2,sve2-bitperm")]
pub fn svbext_u8(op1: svuint8_t, op2: svuint8_t) -> svuint8_t;

/// Gather lower bits from positions selected by bitmask
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svbext[_n_u8])
#[target_feature(enable = "sve,sve2,sve2-bitperm")]
pub fn svbext_n_u8(op1: svuint8_t, op2: u8) -> svuint8_t;

/// Gather lower bits from positions selected by bitmask
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svbext[_u16])
#[target_feature(enable = "sve,sve2,sve2-bitperm")]
pub fn svbext_u16(op1: svuint16_t, op2: svuint16_t) -> svuint16_t;

/// Gather lower bits from positions selected by bitmask
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svbext[_n_u16])
#[target_feature(enable = "sve,sve2,sve2-bitperm")]
pub fn svbext_n_u16(op1: svuint16_t, op2: u16) -> svuint16_t;

/// Gather lower bits from positions selected by bitmask
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svbext[_u32])
#[target_feature(enable = "sve,sve2,sve2-bitperm")]
pub fn svbext_u32(op1: svuint32_t, op2: svuint32_t) -> svuint32_t;

/// Gather lower bits from positions selected by bitmask
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svbext[_n_u32])
#[target_feature(enable = "sve,sve2,sve2-bitperm")]
pub fn svbext_n_u32(op1: svuint32_t, op2: u32) -> svuint32_t;

/// Gather lower bits from positions selected by bitmask
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svbext[_u64])
#[target_feature(enable = "sve,sve2,sve2-bitperm")]
pub fn svbext_u64(op1: svuint64_t, op2: svuint64_t) -> svuint64_t;

/// Gather lower bits from positions selected by bitmask
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svbext[_n_u64])
#[target_feature(enable = "sve,sve2,sve2-bitperm")]
pub fn svbext_n_u64(op1: svuint64_t, op2: u64) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L2346).
