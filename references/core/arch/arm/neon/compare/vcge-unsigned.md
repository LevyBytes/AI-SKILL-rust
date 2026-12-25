# NEON `vcge` and `vcgeq` for unsigned integers: greater than or equal

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcge`

```rust
/// Compare unsigned greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcge_u8)
#[target_feature(enable = "neon")]
pub fn vcge_u8(a: uint8x8_t, b: uint8x8_t) -> uint8x8_t;

/// Compare unsigned greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgeq_u8)
#[target_feature(enable = "neon")]
pub fn vcgeq_u8(a: uint8x16_t, b: uint8x16_t) -> uint8x16_t;

/// Compare unsigned greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcge_u16)
#[target_feature(enable = "neon")]
pub fn vcge_u16(a: uint16x4_t, b: uint16x4_t) -> uint16x4_t;

/// Compare unsigned greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgeq_u16)
#[target_feature(enable = "neon")]
pub fn vcgeq_u16(a: uint16x8_t, b: uint16x8_t) -> uint16x8_t;

/// Compare unsigned greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcge_u32)
#[target_feature(enable = "neon")]
pub fn vcge_u32(a: uint32x2_t, b: uint32x2_t) -> uint32x2_t;

/// Compare unsigned greater than or equal
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcgeq_u32)
#[target_feature(enable = "neon")]
pub fn vcgeq_u32(a: uint32x4_t, b: uint32x4_t) -> uint32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L5776).
