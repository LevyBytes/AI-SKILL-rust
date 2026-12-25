# SVE: the minimum of a vector with `svminv` and `svminnmv`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svminv`

```rust
/// Minimum reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svminv[_f32])
#[target_feature(enable = "sve")]
pub fn svminv_f32(pg: svbool_t, op: svfloat32_t) -> f32;

/// Minimum reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svminv[_f64])
#[target_feature(enable = "sve")]
pub fn svminv_f64(pg: svbool_t, op: svfloat64_t) -> f64;

/// Minimum reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svminv[_s8])
#[target_feature(enable = "sve")]
pub fn svminv_s8(pg: svbool_t, op: svint8_t) -> i8;

/// Minimum reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svminv[_s16])
#[target_feature(enable = "sve")]
pub fn svminv_s16(pg: svbool_t, op: svint16_t) -> i16;

/// Minimum reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svminv[_s32])
#[target_feature(enable = "sve")]
pub fn svminv_s32(pg: svbool_t, op: svint32_t) -> i32;

/// Minimum reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svminv[_s64])
#[target_feature(enable = "sve")]
pub fn svminv_s64(pg: svbool_t, op: svint64_t) -> i64;

/// Minimum reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svminv[_u8])
#[target_feature(enable = "sve")]
pub fn svminv_u8(pg: svbool_t, op: svuint8_t) -> u8;

/// Minimum reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svminv[_u16])
#[target_feature(enable = "sve")]
pub fn svminv_u16(pg: svbool_t, op: svuint16_t) -> u16;
```

```rust
/// Minimum reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svminv[_u32])
#[target_feature(enable = "sve")]
pub fn svminv_u32(pg: svbool_t, op: svuint32_t) -> u32;

/// Minimum reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svminv[_u64])
#[target_feature(enable = "sve")]
pub fn svminv_u64(pg: svbool_t, op: svuint64_t) -> u64;
```

## `svminnmv`

```rust
/// Minimum number reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svminnmv[_f32])
#[target_feature(enable = "sve")]
pub fn svminnmv_f32(pg: svbool_t, op: svfloat32_t) -> f32;

/// Minimum number reduction to scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svminnmv[_f64])
#[target_feature(enable = "sve")]
pub fn svminnmv_f64(pg: svbool_t, op: svfloat64_t) -> f64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L25949).
