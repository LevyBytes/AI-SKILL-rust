# SVE: the maximum of a vector with `svmaxv` and `svmaxnmv`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svmaxv`

```rust
/// Maximum reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmaxv[_f32])
#[target_feature(enable = "sve")]
pub fn svmaxv_f32(pg: svbool_t, op: svfloat32_t) -> f32;

/// Maximum reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmaxv[_f64])
#[target_feature(enable = "sve")]
pub fn svmaxv_f64(pg: svbool_t, op: svfloat64_t) -> f64;

/// Maximum reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmaxv[_s8])
#[target_feature(enable = "sve")]
pub fn svmaxv_s8(pg: svbool_t, op: svint8_t) -> i8;

/// Maximum reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmaxv[_s16])
#[target_feature(enable = "sve")]
pub fn svmaxv_s16(pg: svbool_t, op: svint16_t) -> i16;

/// Maximum reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmaxv[_s32])
#[target_feature(enable = "sve")]
pub fn svmaxv_s32(pg: svbool_t, op: svint32_t) -> i32;

/// Maximum reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmaxv[_s64])
#[target_feature(enable = "sve")]
pub fn svmaxv_s64(pg: svbool_t, op: svint64_t) -> i64;

/// Maximum reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmaxv[_u8])
#[target_feature(enable = "sve")]
pub fn svmaxv_u8(pg: svbool_t, op: svuint8_t) -> u8;

/// Maximum reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmaxv[_u16])
#[target_feature(enable = "sve")]
pub fn svmaxv_u16(pg: svbool_t, op: svuint16_t) -> u16;
```

```rust
/// Maximum reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmaxv[_u32])
#[target_feature(enable = "sve")]
pub fn svmaxv_u32(pg: svbool_t, op: svuint32_t) -> u32;

/// Maximum reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmaxv[_u64])
#[target_feature(enable = "sve")]
pub fn svmaxv_u64(pg: svbool_t, op: svuint64_t) -> u64;
```

## `svmaxnmv`

```rust
/// Maximum number reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmaxnmv[_f32])
#[target_feature(enable = "sve")]
pub fn svmaxnmv_f32(pg: svbool_t, op: svfloat32_t) -> f32;

/// Maximum number reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmaxnmv[_f64])
#[target_feature(enable = "sve")]
pub fn svmaxnmv_f64(pg: svbool_t, op: svfloat64_t) -> f64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L25091).
