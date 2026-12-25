# SVE: the element after the last active one with `svlasta`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svlasta`

```rust
/// Extract element after last
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlasta[_f32])
#[target_feature(enable = "sve")]
pub fn svlasta_f32(pg: svbool_t, op: svfloat32_t) -> f32;

/// Extract element after last
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlasta[_f64])
#[target_feature(enable = "sve")]
pub fn svlasta_f64(pg: svbool_t, op: svfloat64_t) -> f64;

/// Extract element after last
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlasta[_s8])
#[target_feature(enable = "sve")]
pub fn svlasta_s8(pg: svbool_t, op: svint8_t) -> i8;

/// Extract element after last
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlasta[_s16])
#[target_feature(enable = "sve")]
pub fn svlasta_s16(pg: svbool_t, op: svint16_t) -> i16;

/// Extract element after last
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlasta[_s32])
#[target_feature(enable = "sve")]
pub fn svlasta_s32(pg: svbool_t, op: svint32_t) -> i32;

/// Extract element after last
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlasta[_s64])
#[target_feature(enable = "sve")]
pub fn svlasta_s64(pg: svbool_t, op: svint64_t) -> i64;

/// Extract element after last
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlasta[_u8])
#[target_feature(enable = "sve")]
pub fn svlasta_u8(pg: svbool_t, op: svuint8_t) -> u8;

/// Extract element after last
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlasta[_u16])
#[target_feature(enable = "sve")]
pub fn svlasta_u16(pg: svbool_t, op: svuint16_t) -> u16;
```

```rust
/// Extract element after last
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlasta[_u32])
#[target_feature(enable = "sve")]
pub fn svlasta_u32(pg: svbool_t, op: svuint32_t) -> u32;

/// Extract element after last
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlasta[_u64])
#[target_feature(enable = "sve")]
pub fn svlasta_u64(pg: svbool_t, op: svuint64_t) -> u64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L11615).
