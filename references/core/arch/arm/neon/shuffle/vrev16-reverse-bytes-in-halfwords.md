# NEON `vrev16` and `vrev16q`: reversing bytes within 16 bits

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vrev16`

```rust
/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev16_p8)
#[target_feature(enable = "neon")]
pub fn vrev16_p8(a: poly8x8_t) -> poly8x8_t;

/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev16_s8)
#[target_feature(enable = "neon")]
pub fn vrev16_s8(a: int8x8_t) -> int8x8_t;

/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev16_u8)
#[target_feature(enable = "neon")]
pub fn vrev16_u8(a: uint8x8_t) -> uint8x8_t;
```

## `vrev16q`

```rust
/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev16q_p8)
#[target_feature(enable = "neon")]
pub fn vrev16q_p8(a: poly8x16_t) -> poly8x16_t;

/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev16q_s8)
#[target_feature(enable = "neon")]
pub fn vrev16q_s8(a: int8x16_t) -> int8x16_t;

/// Reversing vector elements (swap endianness)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrev16q_u8)
#[target_feature(enable = "neon")]
pub fn vrev16q_u8(a: uint8x16_t) -> uint8x16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L49181).
