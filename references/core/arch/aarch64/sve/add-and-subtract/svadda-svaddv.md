# SVE: summing a vector with `svadda` and `svaddv`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svadda`

```rust
/// Add reduction (strictly-ordered)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svadda[_f32])
#[target_feature(enable = "sve")]
pub fn svadda_f32(pg: svbool_t, initial: f32, op: svfloat32_t) -> f32;

/// Add reduction (strictly-ordered)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svadda[_f64])
#[target_feature(enable = "sve")]
pub fn svadda_f64(pg: svbool_t, initial: f64, op: svfloat64_t) -> f64;
```

## `svaddv`

```rust
/// Add reduction
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaddv[_f32])
#[target_feature(enable = "sve")]
pub fn svaddv_f32(pg: svbool_t, op: svfloat32_t) -> f32;

/// Add reduction
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaddv[_f64])
#[target_feature(enable = "sve")]
pub fn svaddv_f64(pg: svbool_t, op: svfloat64_t) -> f64;

/// Add reduction
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaddv[_s64])
#[target_feature(enable = "sve")]
pub fn svaddv_s64(pg: svbool_t, op: svint64_t) -> i64;

/// Add reduction
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaddv[_u64])
#[target_feature(enable = "sve")]
pub fn svaddv_u64(pg: svbool_t, op: svuint64_t) -> u64;

/// Add reduction
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaddv[_s8])
#[target_feature(enable = "sve")]
pub fn svaddv_s8(pg: svbool_t, op: svint8_t) -> i64;

/// Add reduction
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaddv[_s16])
#[target_feature(enable = "sve")]
pub fn svaddv_s16(pg: svbool_t, op: svint16_t) -> i64;

/// Add reduction
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaddv[_s32])
#[target_feature(enable = "sve")]
pub fn svaddv_s32(pg: svbool_t, op: svint32_t) -> i64;

/// Add reduction
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaddv[_u8])
#[target_feature(enable = "sve")]
pub fn svaddv_u8(pg: svbool_t, op: svuint8_t) -> u64;
```

```rust
/// Add reduction
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaddv[_u16])
#[target_feature(enable = "sve")]
pub fn svaddv_u16(pg: svbool_t, op: svuint16_t) -> u64;

/// Add reduction
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaddv[_u32])
#[target_feature(enable = "sve")]
pub fn svaddv_u32(pg: svbool_t, op: svuint32_t) -> u64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L1513).
