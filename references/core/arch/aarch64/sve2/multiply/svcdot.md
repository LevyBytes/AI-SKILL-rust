# SVE2: complex dot products with `svcdot`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svcdot`

```rust
/// Complex dot product
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcdot_lane[_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svcdot_lane_s32<const IMM_INDEX: i32, const IMM_ROTATION: i32>(
    op1: svint32_t,
    op2: svint8_t,
    op3: svint8_t,
) -> svint32_t;

/// Complex dot product
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcdot_lane[_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svcdot_lane_s64<const IMM_INDEX: i32, const IMM_ROTATION: i32>(
    op1: svint64_t,
    op2: svint16_t,
    op3: svint16_t,
) -> svint64_t;

/// Complex dot product
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcdot[_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svcdot_s32<const IMM_ROTATION: i32>(
    op1: svint32_t,
    op2: svint8_t,
    op3: svint8_t,
) -> svint32_t;

/// Complex dot product
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcdot[_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svcdot_s64<const IMM_ROTATION: i32>(
    op1: svint64_t,
    op2: svint16_t,
    op3: svint16_t,
) -> svint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L3098).
