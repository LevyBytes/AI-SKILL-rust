# SVE: the lane count of a vector value with `svlen`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svlen`

```rust
/// Count the number of elements in a full vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlen[_f32])
#[target_feature(enable = "sve")]
pub fn svlen_f32(_op: svfloat32_t) -> u64;

/// Count the number of elements in a full vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlen[_f64])
#[target_feature(enable = "sve")]
pub fn svlen_f64(_op: svfloat64_t) -> u64;

/// Count the number of elements in a full vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlen[_s8])
#[target_feature(enable = "sve")]
pub fn svlen_s8(_op: svint8_t) -> u64;

/// Count the number of elements in a full vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlen[_s16])
#[target_feature(enable = "sve")]
pub fn svlen_s16(_op: svint16_t) -> u64;

/// Count the number of elements in a full vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlen[_s32])
#[target_feature(enable = "sve")]
pub fn svlen_s32(_op: svint32_t) -> u64;

/// Count the number of elements in a full vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlen[_s64])
#[target_feature(enable = "sve")]
pub fn svlen_s64(_op: svint64_t) -> u64;

/// Count the number of elements in a full vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlen[_u8])
#[target_feature(enable = "sve")]
pub fn svlen_u8(_op: svuint8_t) -> u64;

/// Count the number of elements in a full vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlen[_u16])
#[target_feature(enable = "sve")]
pub fn svlen_u16(_op: svuint16_t) -> u64;
```

```rust
/// Count the number of elements in a full vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlen[_u32])
#[target_feature(enable = "sve")]
pub fn svlen_u32(_op: svuint32_t) -> u64;

/// Count the number of elements in a full vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlen[_u64])
#[target_feature(enable = "sve")]
pub fn svlen_u64(_op: svuint64_t) -> u64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L22458).
