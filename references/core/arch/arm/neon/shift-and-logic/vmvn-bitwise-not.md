# NEON `vmvn` and `vmvnq`: bitwise NOT

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmvn`

```rust
/// Vector bitwise not.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmvn_p8)
#[target_feature(enable = "neon")]
pub fn vmvn_p8(a: poly8x8_t) -> poly8x8_t;

/// Vector bitwise not.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmvn_s16)
#[target_feature(enable = "neon")]
pub fn vmvn_s16(a: int16x4_t) -> int16x4_t;

/// Vector bitwise not.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmvn_s32)
#[target_feature(enable = "neon")]
pub fn vmvn_s32(a: int32x2_t) -> int32x2_t;

/// Vector bitwise not.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmvn_s8)
#[target_feature(enable = "neon")]
pub fn vmvn_s8(a: int8x8_t) -> int8x8_t;

/// Vector bitwise not.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmvn_u16)
#[target_feature(enable = "neon")]
pub fn vmvn_u16(a: uint16x4_t) -> uint16x4_t;

/// Vector bitwise not.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmvn_u32)
#[target_feature(enable = "neon")]
pub fn vmvn_u32(a: uint32x2_t) -> uint32x2_t;

/// Vector bitwise not.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmvn_u8)
#[target_feature(enable = "neon")]
pub fn vmvn_u8(a: uint8x8_t) -> uint8x8_t;

/// Vector bitwise not.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmvnq_p8)
#[target_feature(enable = "neon")]
pub fn vmvnq_p8(a: poly8x16_t) -> poly8x16_t;
```

```rust
/// Vector bitwise not.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmvnq_s16)
#[target_feature(enable = "neon")]
pub fn vmvnq_s16(a: int16x8_t) -> int16x8_t;

/// Vector bitwise not.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmvnq_s32)
#[target_feature(enable = "neon")]
pub fn vmvnq_s32(a: int32x4_t) -> int32x4_t;

/// Vector bitwise not.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmvnq_s8)
#[target_feature(enable = "neon")]
pub fn vmvnq_s8(a: int8x16_t) -> int8x16_t;

/// Vector bitwise not.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmvnq_u16)
#[target_feature(enable = "neon")]
pub fn vmvnq_u16(a: uint16x8_t) -> uint16x8_t;

/// Vector bitwise not.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmvnq_u32)
#[target_feature(enable = "neon")]
pub fn vmvnq_u32(a: uint32x4_t) -> uint32x4_t;

/// Vector bitwise not.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmvnq_u8)
#[target_feature(enable = "neon")]
pub fn vmvnq_u8(a: uint8x16_t) -> uint8x16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L33863).
