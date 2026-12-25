# SVE2: widening multiplication of top elements with `svmullt` on `u16` to `u64`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svmullt`

```rust
/// Multiply long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmullt_lane[_u32])
#[target_feature(enable = "sve,sve2")]
pub fn svmullt_lane_u32<const IMM_INDEX: i32>(
    op1: svuint16_t,
    op2: svuint16_t,
) -> svuint32_t;

/// Multiply long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmullt_lane[_u64])
#[target_feature(enable = "sve,sve2")]
pub fn svmullt_lane_u64<const IMM_INDEX: i32>(
    op1: svuint32_t,
    op2: svuint32_t,
) -> svuint64_t;

/// Multiply long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmullt[_u16])
#[target_feature(enable = "sve,sve2")]
pub fn svmullt_u16(op1: svuint8_t, op2: svuint8_t) -> svuint16_t;

/// Multiply long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmullt[_n_u16])
#[target_feature(enable = "sve,sve2")]
pub fn svmullt_n_u16(op1: svuint8_t, op2: u8) -> svuint16_t;

/// Multiply long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmullt[_u32])
#[target_feature(enable = "sve,sve2")]
pub fn svmullt_u32(op1: svuint16_t, op2: svuint16_t) -> svuint32_t;

/// Multiply long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmullt[_n_u32])
#[target_feature(enable = "sve,sve2")]
pub fn svmullt_n_u32(op1: svuint16_t, op2: u16) -> svuint32_t;

/// Multiply long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmullt[_u64])
#[target_feature(enable = "sve,sve2")]
pub fn svmullt_u64(op1: svuint32_t, op2: svuint32_t) -> svuint64_t;
```

```rust
/// Multiply long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmullt[_n_u64])
#[target_feature(enable = "sve,sve2")]
pub fn svmullt_n_u64(op1: svuint32_t, op2: u32) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L10540).
