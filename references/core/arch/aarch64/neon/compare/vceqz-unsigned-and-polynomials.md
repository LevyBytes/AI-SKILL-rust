# AArch64 NEON `vceqz` and `vceqzq` for unsigned integers and polynomials: comparison with zero

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vceqz`

```rust
/// Signed compare bitwise equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqz_p8)
#[target_feature(enable = "neon")]
pub fn vceqz_p8(a: poly8x8_t) -> uint8x8_t;

/// Signed compare bitwise equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqzq_p8)
#[target_feature(enable = "neon")]
pub fn vceqzq_p8(a: poly8x16_t) -> uint8x16_t;

/// Signed compare bitwise equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqz_p64)
#[target_feature(enable = "neon")]
pub fn vceqz_p64(a: poly64x1_t) -> uint64x1_t;

/// Signed compare bitwise equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqzq_p64)
#[target_feature(enable = "neon")]
pub fn vceqzq_p64(a: poly64x2_t) -> uint64x2_t;

/// Unsigned compare bitwise equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqz_u8)
#[target_feature(enable = "neon")]
pub fn vceqz_u8(a: uint8x8_t) -> uint8x8_t;

/// Unsigned compare bitwise equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqzq_u8)
#[target_feature(enable = "neon")]
pub fn vceqzq_u8(a: uint8x16_t) -> uint8x16_t;

/// Unsigned compare bitwise equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqz_u16)
#[target_feature(enable = "neon")]
pub fn vceqz_u16(a: uint16x4_t) -> uint16x4_t;

/// Unsigned compare bitwise equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqzq_u16)
#[target_feature(enable = "neon")]
pub fn vceqzq_u16(a: uint16x8_t) -> uint16x8_t;
```

```rust
/// Unsigned compare bitwise equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqz_u32)
#[target_feature(enable = "neon")]
pub fn vceqz_u32(a: uint32x2_t) -> uint32x2_t;

/// Unsigned compare bitwise equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqzq_u32)
#[target_feature(enable = "neon")]
pub fn vceqzq_u32(a: uint32x4_t) -> uint32x4_t;

/// Unsigned compare bitwise equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqz_u64)
#[target_feature(enable = "neon")]
pub fn vceqz_u64(a: uint64x1_t) -> uint64x1_t;

/// Unsigned compare bitwise equal to zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vceqzq_u64)
#[target_feature(enable = "neon")]
pub fn vceqzq_u64(a: uint64x2_t) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L1955).
