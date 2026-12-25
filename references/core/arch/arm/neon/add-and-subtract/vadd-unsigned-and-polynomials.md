# NEON `vadd` and `vaddq` for unsigned integers and polynomials: add

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vadd`

```rust
/// Vector add.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vadd_u16)
#[target_feature(enable = "neon")]
pub fn vadd_u16(a: uint16x4_t, b: uint16x4_t) -> uint16x4_t;

/// Vector add.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vadd_u32)
#[target_feature(enable = "neon")]
pub fn vadd_u32(a: uint32x2_t, b: uint32x2_t) -> uint32x2_t;

/// Vector add.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vadd_u8)
#[target_feature(enable = "neon")]
pub fn vadd_u8(a: uint8x8_t, b: uint8x8_t) -> uint8x8_t;

/// Vector add.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddq_u16)
#[target_feature(enable = "neon")]
pub fn vaddq_u16(a: uint16x8_t, b: uint16x8_t) -> uint16x8_t;

/// Vector add.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddq_u32)
#[target_feature(enable = "neon")]
pub fn vaddq_u32(a: uint32x4_t, b: uint32x4_t) -> uint32x4_t;

/// Vector add.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddq_u64)
#[target_feature(enable = "neon")]
pub fn vaddq_u64(a: uint64x2_t, b: uint64x2_t) -> uint64x2_t;

/// Vector add.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddq_u8)
#[target_feature(enable = "neon")]
pub fn vaddq_u8(a: uint8x16_t, b: uint8x16_t) -> uint8x16_t;

/// Bitwise exclusive OR
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vadd_p8)
#[target_feature(enable = "neon")]
pub fn vadd_p8(a: poly8x8_t, b: poly8x8_t) -> poly8x8_t;
```

```rust
/// Bitwise exclusive OR
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddq_p8)
#[target_feature(enable = "neon")]
pub fn vaddq_p8(a: poly8x16_t, b: poly8x16_t) -> poly8x16_t;

/// Bitwise exclusive OR
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vadd_p16)
#[target_feature(enable = "neon")]
pub fn vadd_p16(a: poly16x4_t, b: poly16x4_t) -> poly16x4_t;

/// Bitwise exclusive OR
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddq_p16)
#[target_feature(enable = "neon")]
pub fn vaddq_p16(a: poly16x8_t, b: poly16x8_t) -> poly16x8_t;

/// Bitwise exclusive OR
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vadd_p64)
#[target_feature(enable = "neon")]
pub fn vadd_p64(a: poly64x1_t, b: poly64x1_t) -> poly64x1_t;

/// Bitwise exclusive OR
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddq_p64)
#[target_feature(enable = "neon")]
pub fn vaddq_p64(a: poly64x2_t, b: poly64x2_t) -> poly64x2_t;

/// Bitwise exclusive OR
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaddq_p128)
#[target_feature(enable = "neon")]
pub fn vaddq_p128(a: u128, b: u128) -> u128;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L1810).
