# SVE2: multiplication by an indexed lane with `svmul_lane`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svmul`

```rust
/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmul_lane[_f32])
#[target_feature(enable = "sve,sve2")]
pub fn svmul_lane_f32<const IMM_INDEX: i32>(
    op1: svfloat32_t,
    op2: svfloat32_t,
) -> svfloat32_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmul_lane[_f64])
#[target_feature(enable = "sve,sve2")]
pub fn svmul_lane_f64<const IMM_INDEX: i32>(
    op1: svfloat64_t,
    op2: svfloat64_t,
) -> svfloat64_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmul_lane[_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svmul_lane_s16<const IMM_INDEX: i32>(op1: svint16_t, op2: svint16_t) -> svint16_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmul_lane[_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svmul_lane_s32<const IMM_INDEX: i32>(op1: svint32_t, op2: svint32_t) -> svint32_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmul_lane[_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svmul_lane_s64<const IMM_INDEX: i32>(op1: svint64_t, op2: svint64_t) -> svint64_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmul_lane[_u16])
#[target_feature(enable = "sve,sve2")]
pub fn svmul_lane_u16<const IMM_INDEX: i32>(
    op1: svuint16_t,
    op2: svuint16_t,
) -> svuint16_t;
```

```rust
/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmul_lane[_u32])
#[target_feature(enable = "sve,sve2")]
pub fn svmul_lane_u32<const IMM_INDEX: i32>(
    op1: svuint32_t,
    op2: svuint32_t,
) -> svuint32_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmul_lane[_u64])
#[target_feature(enable = "sve,sve2")]
pub fn svmul_lane_u64<const IMM_INDEX: i32>(
    op1: svuint64_t,
    op2: svuint64_t,
) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L10170).
