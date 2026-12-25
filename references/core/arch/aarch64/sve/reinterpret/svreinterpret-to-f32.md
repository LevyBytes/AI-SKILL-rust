# SVE: reinterpreting any vector as `f32` with `svreinterpret`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svreinterpret`

```rust
/// Reinterpret vector contents
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svreinterpret_f32[_f32])
#[target_feature(enable = "sve")]
pub fn svreinterpret_f32_f32(op: svfloat32_t) -> svfloat32_t;

/// Reinterpret vector contents
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svreinterpret_f32[_f64])
#[target_feature(enable = "sve")]
pub fn svreinterpret_f32_f64(op: svfloat64_t) -> svfloat32_t;

/// Reinterpret vector contents
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svreinterpret_f32[_s8])
#[target_feature(enable = "sve")]
pub fn svreinterpret_f32_s8(op: svint8_t) -> svfloat32_t;

/// Reinterpret vector contents
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svreinterpret_f32[_s16])
#[target_feature(enable = "sve")]
pub fn svreinterpret_f32_s16(op: svint16_t) -> svfloat32_t;

/// Reinterpret vector contents
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svreinterpret_f32[_s32])
#[target_feature(enable = "sve")]
pub fn svreinterpret_f32_s32(op: svint32_t) -> svfloat32_t;

/// Reinterpret vector contents
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svreinterpret_f32[_s64])
#[target_feature(enable = "sve")]
pub fn svreinterpret_f32_s64(op: svint64_t) -> svfloat32_t;

/// Reinterpret vector contents
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svreinterpret_f32[_u8])
#[target_feature(enable = "sve")]
pub fn svreinterpret_f32_u8(op: svuint8_t) -> svfloat32_t;

/// Reinterpret vector contents
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svreinterpret_f32[_u16])
#[target_feature(enable = "sve")]
pub fn svreinterpret_f32_u16(op: svuint16_t) -> svfloat32_t;
```

```rust
/// Reinterpret vector contents
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svreinterpret_f32[_u32])
#[target_feature(enable = "sve")]
pub fn svreinterpret_f32_u32(op: svuint32_t) -> svfloat32_t;

/// Reinterpret vector contents
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svreinterpret_f32[_u64])
#[target_feature(enable = "sve")]
pub fn svreinterpret_f32_u64(op: svuint64_t) -> svfloat32_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L34433).
