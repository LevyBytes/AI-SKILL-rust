# NEON `vcreate`: a D register from the bits of a `u64`

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcreate`

```rust
/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcreate_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vcreate_f16(a: u64) -> float16x4_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcreate_f32)
#[target_feature(enable = "neon")]
pub fn vcreate_f32(a: u64) -> float32x2_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcreate_s8)
#[target_feature(enable = "neon")]
pub fn vcreate_s8(a: u64) -> int8x8_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcreate_s16)
#[target_feature(enable = "neon")]
pub fn vcreate_s16(a: u64) -> int16x4_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcreate_s32)
#[target_feature(enable = "neon")]
pub fn vcreate_s32(a: u64) -> int32x2_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcreate_s64)
#[target_feature(enable = "neon")]
pub fn vcreate_s64(a: u64) -> int64x1_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcreate_u8)
#[target_feature(enable = "neon")]
pub fn vcreate_u8(a: u64) -> uint8x8_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcreate_u16)
#[target_feature(enable = "neon")]
pub fn vcreate_u16(a: u64) -> uint16x4_t;
```

```rust
/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcreate_u32)
#[target_feature(enable = "neon")]
pub fn vcreate_u32(a: u64) -> uint32x2_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcreate_u64)
#[target_feature(enable = "neon")]
pub fn vcreate_u64(a: u64) -> uint64x1_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcreate_p8)
#[target_feature(enable = "neon")]
pub fn vcreate_p8(a: u64) -> poly8x8_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcreate_p16)
#[target_feature(enable = "neon")]
pub fn vcreate_p16(a: u64) -> poly16x4_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcreate_p64)
#[target_feature(enable = "neon,aes")]
pub fn vcreate_p64(a: u64) -> poly64x1_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L8326).
