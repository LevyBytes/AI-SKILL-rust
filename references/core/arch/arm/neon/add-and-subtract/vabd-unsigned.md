# NEON `vabd` and `vabdq` for unsigned integers: absolute difference

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vabd`

```rust
/// Absolute difference between the arguments
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabd_u8)
#[target_feature(enable = "neon")]
pub fn vabd_u8(a: uint8x8_t, b: uint8x8_t) -> uint8x8_t;

/// Absolute difference between the arguments
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabdq_u8)
#[target_feature(enable = "neon")]
pub fn vabdq_u8(a: uint8x16_t, b: uint8x16_t) -> uint8x16_t;

/// Absolute difference between the arguments
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabd_u16)
#[target_feature(enable = "neon")]
pub fn vabd_u16(a: uint16x4_t, b: uint16x4_t) -> uint16x4_t;

/// Absolute difference between the arguments
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabdq_u16)
#[target_feature(enable = "neon")]
pub fn vabdq_u16(a: uint16x8_t, b: uint16x8_t) -> uint16x8_t;

/// Absolute difference between the arguments
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabd_u32)
#[target_feature(enable = "neon")]
pub fn vabd_u32(a: uint32x2_t, b: uint32x2_t) -> uint32x2_t;

/// Absolute difference between the arguments
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vabdq_u32)
#[target_feature(enable = "neon")]
pub fn vabdq_u32(a: uint32x4_t, b: uint32x4_t) -> uint32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L1122).
