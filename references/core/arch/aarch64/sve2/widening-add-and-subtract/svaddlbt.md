# SVE2: long addition of bottom to top elements with `svaddlbt`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svaddlbt`

```rust
/// Add long (bottom + top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaddlbt[_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svaddlbt_s16(op1: svint8_t, op2: svint8_t) -> svint16_t;

/// Add long (bottom + top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaddlbt[_n_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svaddlbt_n_s16(op1: svint8_t, op2: i8) -> svint16_t;

/// Add long (bottom + top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaddlbt[_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svaddlbt_s32(op1: svint16_t, op2: svint16_t) -> svint32_t;

/// Add long (bottom + top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaddlbt[_n_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svaddlbt_n_s32(op1: svint16_t, op2: i16) -> svint32_t;

/// Add long (bottom + top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaddlbt[_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svaddlbt_s64(op1: svint32_t, op2: svint32_t) -> svint64_t;

/// Add long (bottom + top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaddlbt[_n_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svaddlbt_n_s64(op1: svint32_t, op2: i32) -> svint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L1371).
