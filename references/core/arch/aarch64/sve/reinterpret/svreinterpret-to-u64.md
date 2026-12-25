# SVE: reinterpreting any vector as `u64` with `svreinterpret`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svreinterpret`

```rust
/// Reinterpret vector contents
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svreinterpret_u64[_f32])
#[target_feature(enable = "sve")]
pub fn svreinterpret_u64_f32(op: svfloat32_t) -> svuint64_t;

/// Reinterpret vector contents
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svreinterpret_u64[_f64])
#[target_feature(enable = "sve")]
pub fn svreinterpret_u64_f64(op: svfloat64_t) -> svuint64_t;

/// Reinterpret vector contents
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svreinterpret_u64[_s8])
#[target_feature(enable = "sve")]
pub fn svreinterpret_u64_s8(op: svint8_t) -> svuint64_t;

/// Reinterpret vector contents
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svreinterpret_u64[_s16])
#[target_feature(enable = "sve")]
pub fn svreinterpret_u64_s16(op: svint16_t) -> svuint64_t;

/// Reinterpret vector contents
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svreinterpret_u64[_s32])
#[target_feature(enable = "sve")]
pub fn svreinterpret_u64_s32(op: svint32_t) -> svuint64_t;

/// Reinterpret vector contents
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svreinterpret_u64[_s64])
#[target_feature(enable = "sve")]
pub fn svreinterpret_u64_s64(op: svint64_t) -> svuint64_t;

/// Reinterpret vector contents
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svreinterpret_u64[_u8])
#[target_feature(enable = "sve")]
pub fn svreinterpret_u64_u8(op: svuint8_t) -> svuint64_t;

/// Reinterpret vector contents
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svreinterpret_u64[_u16])
#[target_feature(enable = "sve")]
pub fn svreinterpret_u64_u16(op: svuint16_t) -> svuint64_t;
```

```rust
/// Reinterpret vector contents
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svreinterpret_u64[_u32])
#[target_feature(enable = "sve")]
pub fn svreinterpret_u64_u32(op: svuint32_t) -> svuint64_t;

/// Reinterpret vector contents
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svreinterpret_u64[_u64])
#[target_feature(enable = "sve")]
pub fn svreinterpret_u64_u64(op: svuint64_t) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L35153).
