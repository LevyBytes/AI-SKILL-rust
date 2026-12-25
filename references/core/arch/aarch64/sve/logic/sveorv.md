# SVE: bitwise exclusive OR of a whole vector with `sveorv`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `sveorv`

```rust
/// Bitwise exclusive OR reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/sveorv[_s8])
#[target_feature(enable = "sve")]
pub fn sveorv_s8(pg: svbool_t, op: svint8_t) -> i8;

/// Bitwise exclusive OR reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/sveorv[_s16])
#[target_feature(enable = "sve")]
pub fn sveorv_s16(pg: svbool_t, op: svint16_t) -> i16;

/// Bitwise exclusive OR reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/sveorv[_s32])
#[target_feature(enable = "sve")]
pub fn sveorv_s32(pg: svbool_t, op: svint32_t) -> i32;

/// Bitwise exclusive OR reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/sveorv[_s64])
#[target_feature(enable = "sve")]
pub fn sveorv_s64(pg: svbool_t, op: svint64_t) -> i64;

/// Bitwise exclusive OR reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/sveorv[_u8])
#[target_feature(enable = "sve")]
pub fn sveorv_u8(pg: svbool_t, op: svuint8_t) -> u8;

/// Bitwise exclusive OR reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/sveorv[_u16])
#[target_feature(enable = "sve")]
pub fn sveorv_u16(pg: svbool_t, op: svuint16_t) -> u16;

/// Bitwise exclusive OR reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/sveorv[_u32])
#[target_feature(enable = "sve")]
pub fn sveorv_u32(pg: svbool_t, op: svuint32_t) -> u32;

/// Bitwise exclusive OR reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/sveorv[_u64])
#[target_feature(enable = "sve")]
pub fn sveorv_u64(pg: svbool_t, op: svuint64_t) -> u64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L10527).
