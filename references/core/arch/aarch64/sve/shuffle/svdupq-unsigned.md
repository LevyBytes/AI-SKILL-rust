# SVE: broadcasting a quadword of unsigned integers with `svdupq_lane` and `svdupq_n`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svdupq`

```rust
/// Broadcast a quadword of scalars
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdupq_lane[_u8])
#[target_feature(enable = "sve")]
pub fn svdupq_lane_u8(data: svuint8_t, index: u64) -> svuint8_t;

/// Broadcast a quadword of scalars
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdupq_lane[_u16])
#[target_feature(enable = "sve")]
pub fn svdupq_lane_u16(data: svuint16_t, index: u64) -> svuint16_t;

/// Broadcast a quadword of scalars
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdupq_lane[_u32])
#[target_feature(enable = "sve")]
pub fn svdupq_lane_u32(data: svuint32_t, index: u64) -> svuint32_t;

/// Broadcast a quadword of scalars
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdupq_lane[_u64])
#[target_feature(enable = "sve")]
pub fn svdupq_lane_u64(data: svuint64_t, index: u64) -> svuint64_t;

/// Broadcast a quadword of scalars
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdupq[_n]_u32)
#[target_feature(enable = "sve")]
pub fn svdupq_n_u32(x0: u32, x1: u32, x2: u32, x3: u32) -> svuint32_t;

/// Broadcast a quadword of scalars
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdupq[_n]_u64)
#[target_feature(enable = "sve")]
pub fn svdupq_n_u64(x0: u64, x1: u64) -> svuint64_t;
```

```rust
/// Broadcast a quadword of scalars
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdupq[_n]_u16)
#[target_feature(enable = "sve")]
pub fn svdupq_n_u16(
    x0: u16,
    x1: u16,
    x2: u16,
    x3: u16,
    x4: u16,
    x5: u16,
    x6: u16,
    x7: u16,
) -> svuint16_t;

/// Broadcast a quadword of scalars
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdupq[_n]_u8)
#[target_feature(enable = "sve")]
pub fn svdupq_n_u8(
    x0: u8,
    x1: u8,
    x2: u8,
    x3: u8,
    x4: u8,
    x5: u8,
    x6: u8,
    x7: u8,
    x8: u8,
    x9: u8,
    x10: u8,
    x11: u8,
    x12: u8,
    x13: u8,
    x14: u8,
    x15: u8,
) -> svuint8_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L9721).
