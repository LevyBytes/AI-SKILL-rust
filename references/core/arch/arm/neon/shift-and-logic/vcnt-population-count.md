# NEON `vcnt` and `vcntq`: counting set bits per byte

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcnt`

```rust
/// Population count per byte.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcnt_s8)
#[target_feature(enable = "neon")]
pub fn vcnt_s8(a: int8x8_t) -> int8x8_t;

/// Population count per byte.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcntq_s8)
#[target_feature(enable = "neon")]
pub fn vcntq_s8(a: int8x16_t) -> int8x16_t;

/// Population count per byte.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcnt_u8)
#[target_feature(enable = "neon")]
pub fn vcnt_u8(a: uint8x8_t) -> uint8x8_t;

/// Population count per byte.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcntq_u8)
#[target_feature(enable = "neon")]
pub fn vcntq_u8(a: uint8x16_t) -> uint8x16_t;

/// Population count per byte.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcnt_p8)
#[target_feature(enable = "neon")]
pub fn vcnt_p8(a: poly8x8_t) -> poly8x8_t;

/// Population count per byte.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcntq_p8)
#[target_feature(enable = "neon")]
pub fn vcntq_p8(a: poly8x16_t) -> poly8x16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L7652).
