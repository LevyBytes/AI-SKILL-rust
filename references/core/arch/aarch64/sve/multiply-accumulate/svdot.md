# SVE: dot products of same-sign integers with `svdot`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svdot`

```rust
/// Dot product
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdot_lane[_s32])
#[target_feature(enable = "sve")]
pub fn svdot_lane_s32<const IMM_INDEX: i32>(
    op1: svint32_t,
    op2: svint8_t,
    op3: svint8_t,
) -> svint32_t;

/// Dot product
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdot_lane[_s64])
#[target_feature(enable = "sve")]
pub fn svdot_lane_s64<const IMM_INDEX: i32>(
    op1: svint64_t,
    op2: svint16_t,
    op3: svint16_t,
) -> svint64_t;

/// Dot product
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdot_lane[_u32])
#[target_feature(enable = "sve")]
pub fn svdot_lane_u32<const IMM_INDEX: i32>(
    op1: svuint32_t,
    op2: svuint8_t,
    op3: svuint8_t,
) -> svuint32_t;

/// Dot product
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdot_lane[_u64])
#[target_feature(enable = "sve")]
pub fn svdot_lane_u64<const IMM_INDEX: i32>(
    op1: svuint64_t,
    op2: svuint16_t,
    op3: svuint16_t,
) -> svuint64_t;

/// Dot product
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdot[_s32])
#[target_feature(enable = "sve")]
pub fn svdot_s32(op1: svint32_t, op2: svint8_t, op3: svint8_t) -> svint32_t;
```

```rust
/// Dot product
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdot[_n_s32])
#[target_feature(enable = "sve")]
pub fn svdot_n_s32(op1: svint32_t, op2: svint8_t, op3: i8) -> svint32_t;

/// Dot product
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdot[_s64])
#[target_feature(enable = "sve")]
pub fn svdot_s64(op1: svint64_t, op2: svint16_t, op3: svint16_t) -> svint64_t;

/// Dot product
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdot[_n_s64])
#[target_feature(enable = "sve")]
pub fn svdot_n_s64(op1: svint64_t, op2: svint16_t, op3: i16) -> svint64_t;

/// Dot product
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdot[_u32])
#[target_feature(enable = "sve")]
pub fn svdot_u32(op1: svuint32_t, op2: svuint8_t, op3: svuint8_t) -> svuint32_t;

/// Dot product
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdot[_n_u32])
#[target_feature(enable = "sve")]
pub fn svdot_n_u32(op1: svuint32_t, op2: svuint8_t, op3: u8) -> svuint32_t;

/// Dot product
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdot[_u64])
#[target_feature(enable = "sve")]
pub fn svdot_u64(op1: svuint64_t, op2: svuint16_t, op3: svuint16_t) -> svuint64_t;

/// Dot product
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdot[_n_u64])
#[target_feature(enable = "sve")]
pub fn svdot_n_u64(op1: svuint64_t, op2: svuint16_t, op3: u16) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L8875).
