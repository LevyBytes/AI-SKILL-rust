# NEON `vext` and `vextq` for unsigned integers and polynomials: extracting from a pair of vectors

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vext`

```rust
/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vext_u32)
#[target_feature(enable = "neon")]
pub fn vext_u32(a: uint32x2_t, b: uint32x2_t, const N: i32) -> uint32x2_t;

/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vext_u64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vext_u64(a: uint64x1_t, _b: uint64x1_t, const N: i32) -> uint64x1_t;

/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vext_u8)
#[target_feature(enable = "neon")]
pub fn vext_u8(a: uint8x8_t, b: uint8x8_t, const N: i32) -> uint8x8_t;

/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vextq_u16)
#[target_feature(enable = "neon")]
pub fn vextq_u16(a: uint16x8_t, b: uint16x8_t, const N: i32) -> uint16x8_t;

/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vext_u16)
#[target_feature(enable = "neon")]
pub fn vext_u16(a: uint16x4_t, b: uint16x4_t, const N: i32) -> uint16x4_t;

/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vextq_u32)
#[target_feature(enable = "neon")]
pub fn vextq_u32(a: uint32x4_t, b: uint32x4_t, const N: i32) -> uint32x4_t;

/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vextq_u64)
#[target_feature(enable = "neon")]
pub fn vextq_u64(a: uint64x2_t, b: uint64x2_t, const N: i32) -> uint64x2_t;
```

```rust
/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vextq_u8)
#[target_feature(enable = "neon")]
pub fn vextq_u8(a: uint8x16_t, b: uint8x16_t, const N: i32) -> uint8x16_t;

/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vext_p8)
#[target_feature(enable = "neon")]
pub fn vext_p8(a: poly8x8_t, b: poly8x8_t, const N: i32) -> poly8x8_t;

/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vextq_p16)
#[target_feature(enable = "neon")]
pub fn vextq_p16(a: poly16x8_t, b: poly16x8_t, const N: i32) -> poly16x8_t;

/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vext_p16)
#[target_feature(enable = "neon")]
pub fn vext_p16(a: poly16x4_t, b: poly16x4_t, const N: i32) -> poly16x4_t;

/// Extract vector from pair of vectors
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vextq_p8)
#[target_feature(enable = "neon")]
pub fn vextq_p8(a: poly8x16_t, b: poly8x16_t, const N: i32) -> poly8x16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L13533).
