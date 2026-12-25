# AArch64 NEON `vminv` and `vminvq` for unsigned integers: minimum across a vector

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vminv`

```rust
/// Horizontal vector min.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminv_u8)
#[target_feature(enable = "neon")]
pub fn vminv_u8(a: uint8x8_t) -> u8;

/// Horizontal vector min.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminvq_u8)
#[target_feature(enable = "neon")]
pub fn vminvq_u8(a: uint8x16_t) -> u8;

/// Horizontal vector min.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminv_u16)
#[target_feature(enable = "neon")]
pub fn vminv_u16(a: uint16x4_t) -> u16;

/// Horizontal vector min.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminvq_u16)
#[target_feature(enable = "neon")]
pub fn vminvq_u16(a: uint16x8_t) -> u16;

/// Horizontal vector min.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminv_u32)
#[target_feature(enable = "neon")]
pub fn vminv_u32(a: uint32x2_t) -> u32;

/// Horizontal vector min.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vminvq_u32)
#[target_feature(enable = "neon")]
pub fn vminvq_u32(a: uint32x4_t) -> u32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L12738).
