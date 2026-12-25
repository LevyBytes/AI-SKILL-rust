# SVE: the element after the last active one, or a fallback, with `svclasta` on `u8` to `u64`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svclasta`

```rust
/// Conditionally extract element after last
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclasta[_u8])
#[target_feature(enable = "sve")]
pub fn svclasta_u8(pg: svbool_t, fallback: svuint8_t, data: svuint8_t) -> svuint8_t;

/// Conditionally extract element after last
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclasta[_u16])
#[target_feature(enable = "sve")]
pub fn svclasta_u16(pg: svbool_t, fallback: svuint16_t, data: svuint16_t) -> svuint16_t;

/// Conditionally extract element after last
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclasta[_u32])
#[target_feature(enable = "sve")]
pub fn svclasta_u32(pg: svbool_t, fallback: svuint32_t, data: svuint32_t) -> svuint32_t;

/// Conditionally extract element after last
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclasta[_u64])
#[target_feature(enable = "sve")]
pub fn svclasta_u64(pg: svbool_t, fallback: svuint64_t, data: svuint64_t) -> svuint64_t;

/// Conditionally extract element after last
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclasta[_n_u8])
#[target_feature(enable = "sve")]
pub fn svclasta_n_u8(pg: svbool_t, fallback: u8, data: svuint8_t) -> u8;

/// Conditionally extract element after last
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclasta[_n_u16])
#[target_feature(enable = "sve")]
pub fn svclasta_n_u16(pg: svbool_t, fallback: u16, data: svuint16_t) -> u16;

/// Conditionally extract element after last
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclasta[_n_u32])
#[target_feature(enable = "sve")]
pub fn svclasta_n_u32(pg: svbool_t, fallback: u32, data: svuint32_t) -> u32;

/// Conditionally extract element after last
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclasta[_n_u64])
#[target_feature(enable = "sve")]
pub fn svclasta_n_u64(pg: svbool_t, fallback: u64, data: svuint64_t) -> u64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L3671).
