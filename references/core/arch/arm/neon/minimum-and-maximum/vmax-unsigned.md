# NEON `vmax` and `vmaxq` for unsigned integers: maximum

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmax`

```rust
/// Maximum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmax_u8)
#[target_feature(enable = "neon")]
pub fn vmax_u8(a: uint8x8_t, b: uint8x8_t) -> uint8x8_t;

/// Maximum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxq_u8)
#[target_feature(enable = "neon")]
pub fn vmaxq_u8(a: uint8x16_t, b: uint8x16_t) -> uint8x16_t;

/// Maximum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmax_u16)
#[target_feature(enable = "neon")]
pub fn vmax_u16(a: uint16x4_t, b: uint16x4_t) -> uint16x4_t;

/// Maximum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxq_u16)
#[target_feature(enable = "neon")]
pub fn vmaxq_u16(a: uint16x8_t, b: uint16x8_t) -> uint16x8_t;

/// Maximum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmax_u32)
#[target_feature(enable = "neon")]
pub fn vmax_u32(a: uint32x2_t, b: uint32x2_t) -> uint32x2_t;

/// Maximum (vector)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxq_u32)
#[target_feature(enable = "neon")]
pub fn vmaxq_u32(a: uint32x4_t, b: uint32x4_t) -> uint32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L27958).
