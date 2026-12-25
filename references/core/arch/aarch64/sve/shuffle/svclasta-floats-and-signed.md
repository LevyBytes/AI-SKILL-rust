# SVE: the element after the last active one, or a fallback, with `svclasta` on `f32`, `f64` and `s8` to `s64`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svclasta`

```rust
/// Conditionally extract element after last
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclasta[_f32])
#[target_feature(enable = "sve")]
pub fn svclasta_f32(pg: svbool_t, fallback: svfloat32_t, data: svfloat32_t) -> svfloat32_t;

/// Conditionally extract element after last
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclasta[_f64])
#[target_feature(enable = "sve")]
pub fn svclasta_f64(pg: svbool_t, fallback: svfloat64_t, data: svfloat64_t) -> svfloat64_t;

/// Conditionally extract element after last
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclasta[_n_f32])
#[target_feature(enable = "sve")]
pub fn svclasta_n_f32(pg: svbool_t, fallback: f32, data: svfloat32_t) -> f32;

/// Conditionally extract element after last
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclasta[_n_f64])
#[target_feature(enable = "sve")]
pub fn svclasta_n_f64(pg: svbool_t, fallback: f64, data: svfloat64_t) -> f64;

/// Conditionally extract element after last
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclasta[_s8])
#[target_feature(enable = "sve")]
pub fn svclasta_s8(pg: svbool_t, fallback: svint8_t, data: svint8_t) -> svint8_t;

/// Conditionally extract element after last
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclasta[_s16])
#[target_feature(enable = "sve")]
pub fn svclasta_s16(pg: svbool_t, fallback: svint16_t, data: svint16_t) -> svint16_t;

/// Conditionally extract element after last
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclasta[_s32])
#[target_feature(enable = "sve")]
pub fn svclasta_s32(pg: svbool_t, fallback: svint32_t, data: svint32_t) -> svint32_t;

/// Conditionally extract element after last
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclasta[_s64])
#[target_feature(enable = "sve")]
pub fn svclasta_s64(pg: svbool_t, fallback: svint64_t, data: svint64_t) -> svint64_t;
```

```rust
/// Conditionally extract element after last
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclasta[_n_s8])
#[target_feature(enable = "sve")]
pub fn svclasta_n_s8(pg: svbool_t, fallback: i8, data: svint8_t) -> i8;

/// Conditionally extract element after last
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclasta[_n_s16])
#[target_feature(enable = "sve")]
pub fn svclasta_n_s16(pg: svbool_t, fallback: i16, data: svint16_t) -> i16;

/// Conditionally extract element after last
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclasta[_n_s32])
#[target_feature(enable = "sve")]
pub fn svclasta_n_s32(pg: svbool_t, fallback: i32, data: svint32_t) -> i32;

/// Conditionally extract element after last
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclasta[_n_s64])
#[target_feature(enable = "sve")]
pub fn svclasta_n_s64(pg: svbool_t, fallback: i64, data: svint64_t) -> i64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L3593).
