# NEON `vtst` and `vtstq` for unsigned integers: testing bits

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vtst`

```rust
/// Unsigned compare bitwise Test bits nonzero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtst_u8)
#[target_feature(enable = "neon")]
pub fn vtst_u8(a: uint8x8_t, b: uint8x8_t) -> uint8x8_t;

/// Unsigned compare bitwise Test bits nonzero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtstq_u8)
#[target_feature(enable = "neon")]
pub fn vtstq_u8(a: uint8x16_t, b: uint8x16_t) -> uint8x16_t;

/// Unsigned compare bitwise Test bits nonzero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtst_u16)
#[target_feature(enable = "neon")]
pub fn vtst_u16(a: uint16x4_t, b: uint16x4_t) -> uint16x4_t;

/// Unsigned compare bitwise Test bits nonzero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtstq_u16)
#[target_feature(enable = "neon")]
pub fn vtstq_u16(a: uint16x8_t, b: uint16x8_t) -> uint16x8_t;

/// Unsigned compare bitwise Test bits nonzero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtst_u32)
#[target_feature(enable = "neon")]
pub fn vtst_u32(a: uint32x2_t, b: uint32x2_t) -> uint32x2_t;

/// Unsigned compare bitwise Test bits nonzero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtstq_u32)
#[target_feature(enable = "neon")]
pub fn vtstq_u32(a: uint32x4_t, b: uint32x4_t) -> uint32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L68148).
