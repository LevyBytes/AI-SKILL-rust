# NEON `vsub` and `vsubq` for unsigned integers: subtract

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vsub`

```rust
/// Subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsub_u16)
#[target_feature(enable = "neon")]
pub fn vsub_u16(a: uint16x4_t, b: uint16x4_t) -> uint16x4_t;

/// Subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsubq_u16)
#[target_feature(enable = "neon")]
pub fn vsubq_u16(a: uint16x8_t, b: uint16x8_t) -> uint16x8_t;

/// Subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsub_u32)
#[target_feature(enable = "neon")]
pub fn vsub_u32(a: uint32x2_t, b: uint32x2_t) -> uint32x2_t;

/// Subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsubq_u32)
#[target_feature(enable = "neon")]
pub fn vsubq_u32(a: uint32x4_t, b: uint32x4_t) -> uint32x4_t;

/// Subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsub_u64)
#[target_feature(enable = "neon")]
pub fn vsub_u64(a: uint64x1_t, b: uint64x1_t) -> uint64x1_t;

/// Subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsubq_u64)
#[target_feature(enable = "neon")]
pub fn vsubq_u64(a: uint64x2_t, b: uint64x2_t) -> uint64x2_t;

/// Subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsub_u8)
#[target_feature(enable = "neon")]
pub fn vsub_u8(a: uint8x8_t, b: uint8x8_t) -> uint8x8_t;

/// Subtract
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsubq_u8)
#[target_feature(enable = "neon")]
pub fn vsubq_u8(a: uint8x16_t, b: uint8x16_t) -> uint8x16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L65065).
