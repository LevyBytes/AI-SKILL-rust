# NEON `vzip` and `vzipq` for unsigned integers and polynomials: zipping

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vzip`

```rust
/// Zip vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vzip_u32)
#[target_feature(enable = "neon")]
pub fn vzip_u32(a: uint32x2_t, b: uint32x2_t) -> uint32x2x2_t;

/// Zip vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vzip_u8)
#[target_feature(enable = "neon")]
pub fn vzip_u8(a: uint8x8_t, b: uint8x8_t) -> uint8x8x2_t;

/// Zip vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vzip_u16)
#[target_feature(enable = "neon")]
pub fn vzip_u16(a: uint16x4_t, b: uint16x4_t) -> uint16x4x2_t;

/// Zip vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vzipq_u8)
#[target_feature(enable = "neon")]
pub fn vzipq_u8(a: uint8x16_t, b: uint8x16_t) -> uint8x16x2_t;

/// Zip vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vzipq_u16)
#[target_feature(enable = "neon")]
pub fn vzipq_u16(a: uint16x8_t, b: uint16x8_t) -> uint16x8x2_t;

/// Zip vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vzipq_u32)
#[target_feature(enable = "neon")]
pub fn vzipq_u32(a: uint32x4_t, b: uint32x4_t) -> uint32x4x2_t;

/// Zip vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vzip_p8)
#[target_feature(enable = "neon")]
pub fn vzip_p8(a: poly8x8_t, b: poly8x8_t) -> poly8x8x2_t;

/// Zip vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vzip_p16)
#[target_feature(enable = "neon")]
pub fn vzip_p16(a: poly16x4_t, b: poly16x4_t) -> poly16x4x2_t;
```

```rust
/// Zip vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vzipq_p8)
#[target_feature(enable = "neon")]
pub fn vzipq_p8(a: poly8x16_t, b: poly8x16_t) -> poly8x16x2_t;

/// Zip vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vzipq_p16)
#[target_feature(enable = "neon")]
pub fn vzipq_p16(a: poly16x8_t, b: poly16x8_t) -> poly16x8x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L70214).
