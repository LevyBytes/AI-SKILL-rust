# SVE: packing active elements with `svcompact`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svcompact`

```rust
/// Shuffle active elements of vector to the right and fill with zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcompact[_f32])
#[target_feature(enable = "sve")]
pub fn svcompact_f32(pg: svbool_t, op: svfloat32_t) -> svfloat32_t;

/// Shuffle active elements of vector to the right and fill with zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcompact[_f64])
#[target_feature(enable = "sve")]
pub fn svcompact_f64(pg: svbool_t, op: svfloat64_t) -> svfloat64_t;

/// Shuffle active elements of vector to the right and fill with zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcompact[_s32])
#[target_feature(enable = "sve")]
pub fn svcompact_s32(pg: svbool_t, op: svint32_t) -> svint32_t;

/// Shuffle active elements of vector to the right and fill with zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcompact[_s64])
#[target_feature(enable = "sve")]
pub fn svcompact_s64(pg: svbool_t, op: svint64_t) -> svint64_t;

/// Shuffle active elements of vector to the right and fill with zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcompact[_u32])
#[target_feature(enable = "sve")]
pub fn svcompact_u32(pg: svbool_t, op: svuint32_t) -> svuint32_t;

/// Shuffle active elements of vector to the right and fill with zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcompact[_u64])
#[target_feature(enable = "sve")]
pub fn svcompact_u64(pg: svbool_t, op: svuint64_t) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L7250).
