# SVE: a tuple of four vectors with `svcreate4` on `u8` to `u64`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svcreate4`

```rust
/// Create a tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcreate4[_u8])
#[target_feature(enable = "sve")]
pub fn svcreate4_u8(
    x0: svuint8_t,
    x1: svuint8_t,
    x2: svuint8_t,
    x3: svuint8_t,
) -> svuint8x4_t;

/// Create a tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcreate4[_u16])
#[target_feature(enable = "sve")]
pub fn svcreate4_u16(
    x0: svuint16_t,
    x1: svuint16_t,
    x2: svuint16_t,
    x3: svuint16_t,
) -> svuint16x4_t;

/// Create a tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcreate4[_u32])
#[target_feature(enable = "sve")]
pub fn svcreate4_u32(
    x0: svuint32_t,
    x1: svuint32_t,
    x2: svuint32_t,
    x3: svuint32_t,
) -> svuint32x4_t;

/// Create a tuple of four vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcreate4[_u64])
#[target_feature(enable = "sve")]
pub fn svcreate4_u64(
    x0: svuint64_t,
    x1: svuint64_t,
    x2: svuint64_t,
    x3: svuint64_t,
) -> svuint64x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L7549).
