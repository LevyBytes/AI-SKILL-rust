# AArch64 NEON `vmaxv` and `vmaxvq` for unsigned integers: maximum across a vector

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmaxv`

```rust
/// Horizontal vector max.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxv_u8)
#[target_feature(enable = "neon")]
pub fn vmaxv_u8(a: uint8x8_t) -> u8;

/// Horizontal vector max.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxvq_u8)
#[target_feature(enable = "neon")]
pub fn vmaxvq_u8(a: uint8x16_t) -> u8;

/// Horizontal vector max.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxv_u16)
#[target_feature(enable = "neon")]
pub fn vmaxv_u16(a: uint16x4_t) -> u16;

/// Horizontal vector max.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxvq_u16)
#[target_feature(enable = "neon")]
pub fn vmaxvq_u16(a: uint16x8_t) -> u16;

/// Horizontal vector max.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxv_u32)
#[target_feature(enable = "neon")]
pub fn vmaxv_u32(a: uint32x2_t) -> u32;

/// Horizontal vector max.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmaxvq_u32)
#[target_feature(enable = "neon")]
pub fn vmaxvq_u32(a: uint32x4_t) -> u32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L12368).
