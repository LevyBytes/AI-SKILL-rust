# SVE: linear series with `svindex`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svindex`

```rust
/// Create linear series
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svindex_s8)
#[target_feature(enable = "sve")]
pub fn svindex_s8(base: i8, step: i8) -> svint8_t;

/// Create linear series
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svindex_s16)
#[target_feature(enable = "sve")]
pub fn svindex_s16(base: i16, step: i16) -> svint16_t;

/// Create linear series
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svindex_s32)
#[target_feature(enable = "sve")]
pub fn svindex_s32(base: i32, step: i32) -> svint32_t;

/// Create linear series
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svindex_s64)
#[target_feature(enable = "sve")]
pub fn svindex_s64(base: i64, step: i64) -> svint64_t;

/// Create linear series
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svindex_u8)
#[target_feature(enable = "sve")]
pub fn svindex_u8(base: u8, step: u8) -> svuint8_t;

/// Create linear series
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svindex_u16)
#[target_feature(enable = "sve")]
pub fn svindex_u16(base: u16, step: u16) -> svuint16_t;

/// Create linear series
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svindex_u32)
#[target_feature(enable = "sve")]
pub fn svindex_u32(base: u32, step: u32) -> svuint32_t;

/// Create linear series
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svindex_u64)
#[target_feature(enable = "sve")]
pub fn svindex_u64(base: u64, step: u64) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L11413).
