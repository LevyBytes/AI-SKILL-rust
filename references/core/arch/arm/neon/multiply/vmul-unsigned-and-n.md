# NEON `vmul` and `vmul_n` for unsigned integers: multiply

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmul`

```rust
/// Vector multiply by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmul_n_u16)
#[target_feature(enable = "neon")]
pub fn vmul_n_u16(a: uint16x4_t, b: u16) -> uint16x4_t;

/// Vector multiply by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulq_n_u16)
#[target_feature(enable = "neon")]
pub fn vmulq_n_u16(a: uint16x8_t, b: u16) -> uint16x8_t;

/// Vector multiply by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmul_n_u32)
#[target_feature(enable = "neon")]
pub fn vmul_n_u32(a: uint32x2_t, b: u32) -> uint32x2_t;

/// Vector multiply by scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulq_n_u32)
#[target_feature(enable = "neon")]
pub fn vmulq_n_u32(a: uint32x4_t, b: u32) -> uint32x4_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmul_u16)
#[target_feature(enable = "neon")]
pub fn vmul_u16(a: uint16x4_t, b: uint16x4_t) -> uint16x4_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulq_u16)
#[target_feature(enable = "neon")]
pub fn vmulq_u16(a: uint16x8_t, b: uint16x8_t) -> uint16x8_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmul_u32)
#[target_feature(enable = "neon")]
pub fn vmul_u32(a: uint32x2_t, b: uint32x2_t) -> uint32x2_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulq_u32)
#[target_feature(enable = "neon")]
pub fn vmulq_u32(a: uint32x4_t, b: uint32x4_t) -> uint32x4_t;
```

```rust
/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmul_u8)
#[target_feature(enable = "neon")]
pub fn vmul_u8(a: uint8x8_t, b: uint8x8_t) -> uint8x8_t;

/// Multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulq_u8)
#[target_feature(enable = "neon")]
pub fn vmulq_u8(a: uint8x16_t, b: uint8x16_t) -> uint8x16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L33046).
