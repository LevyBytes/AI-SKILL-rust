# SVE: broadcasting a quadword of signed integers with `svdupq_lane` and `svdupq_n`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svdupq`

```rust
/// Broadcast a quadword of scalars
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdupq_lane[_s8])
#[target_feature(enable = "sve")]
pub fn svdupq_lane_s8(data: svint8_t, index: u64) -> svint8_t;

/// Broadcast a quadword of scalars
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdupq_lane[_s16])
#[target_feature(enable = "sve")]
pub fn svdupq_lane_s16(data: svint16_t, index: u64) -> svint16_t;

/// Broadcast a quadword of scalars
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdupq_lane[_s32])
#[target_feature(enable = "sve")]
pub fn svdupq_lane_s32(data: svint32_t, index: u64) -> svint32_t;

/// Broadcast a quadword of scalars
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdupq_lane[_s64])
#[target_feature(enable = "sve")]
pub fn svdupq_lane_s64(data: svint64_t, index: u64) -> svint64_t;

/// Broadcast a quadword of scalars
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdupq[_n]_s32)
#[target_feature(enable = "sve")]
pub fn svdupq_n_s32(x0: i32, x1: i32, x2: i32, x3: i32) -> svint32_t;

/// Broadcast a quadword of scalars
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdupq[_n]_s64)
#[target_feature(enable = "sve")]
pub fn svdupq_n_s64(x0: i64, x1: i64) -> svint64_t;
```

```rust
/// Broadcast a quadword of scalars
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdupq[_n]_s16)
#[target_feature(enable = "sve")]
pub fn svdupq_n_s16(
    x0: i16,
    x1: i16,
    x2: i16,
    x3: i16,
    x4: i16,
    x5: i16,
    x6: i16,
    x7: i16,
) -> svint16_t;

/// Broadcast a quadword of scalars
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdupq[_n]_s8)
#[target_feature(enable = "sve")]
pub fn svdupq_n_s8(
    x0: i8,
    x1: i8,
    x2: i8,
    x3: i8,
    x4: i8,
    x5: i8,
    x6: i8,
    x7: i8,
    x8: i8,
    x9: i8,
    x10: i8,
    x11: i8,
    x12: i8,
    x13: i8,
    x14: i8,
    x15: i8,
) -> svint8_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L9657).
