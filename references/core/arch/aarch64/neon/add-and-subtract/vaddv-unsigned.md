# AArch64 NEON `vaddv` and `vaddvq` for unsigned integers: sum of all lanes

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vaddv`

```rust
/// Add across vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddv_u32)
#[target_feature(enable = "neon")]
pub fn vaddv_u32(a: uint32x2_t) -> u32;

/// Add across vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddv_u8)
#[target_feature(enable = "neon")]
pub fn vaddv_u8(a: uint8x8_t) -> u8;

/// Add across vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddvq_u8)
#[target_feature(enable = "neon")]
pub fn vaddvq_u8(a: uint8x16_t) -> u8;

/// Add across vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddv_u16)
#[target_feature(enable = "neon")]
pub fn vaddv_u16(a: uint16x4_t) -> u16;

/// Add across vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddvq_u16)
#[target_feature(enable = "neon")]
pub fn vaddvq_u16(a: uint16x8_t) -> u16;

/// Add across vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddvq_u32)
#[target_feature(enable = "neon")]
pub fn vaddvq_u32(a: uint32x4_t) -> u32;

/// Add across vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddvq_u64)
#[target_feature(enable = "neon")]
pub fn vaddvq_u64(a: uint64x2_t) -> u64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L675).
