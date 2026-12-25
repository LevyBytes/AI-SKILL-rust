# SVE: bitwise AND of a whole vector with `svandv`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svandv`

```rust
/// Bitwise AND reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svandv[_s8])
#[target_feature(enable = "sve")]
pub fn svandv_s8(pg: svbool_t, op: svint8_t) -> i8;

/// Bitwise AND reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svandv[_s16])
#[target_feature(enable = "sve")]
pub fn svandv_s16(pg: svbool_t, op: svint16_t) -> i16;

/// Bitwise AND reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svandv[_s32])
#[target_feature(enable = "sve")]
pub fn svandv_s32(pg: svbool_t, op: svint32_t) -> i32;

/// Bitwise AND reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svandv[_s64])
#[target_feature(enable = "sve")]
pub fn svandv_s64(pg: svbool_t, op: svint64_t) -> i64;

/// Bitwise AND reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svandv[_u8])
#[target_feature(enable = "sve")]
pub fn svandv_u8(pg: svbool_t, op: svuint8_t) -> u8;

/// Bitwise AND reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svandv[_u16])
#[target_feature(enable = "sve")]
pub fn svandv_u16(pg: svbool_t, op: svuint16_t) -> u16;

/// Bitwise AND reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svandv[_u32])
#[target_feature(enable = "sve")]
pub fn svandv_u32(pg: svbool_t, op: svuint32_t) -> u32;

/// Bitwise AND reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svandv[_u64])
#[target_feature(enable = "sve")]
pub fn svandv_u64(pg: svbool_t, op: svuint64_t) -> u64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L2306).
