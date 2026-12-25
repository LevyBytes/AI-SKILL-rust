# NEON `vld3_dup` for unsigned integers: one structure to all lanes

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vld3_dup`

```rust
/// Load single 3-element structure and replicate to all lanes of three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld3_dup_u64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld3_dup_u64(a: *const u64) -> uint64x1x3_t;

/// Load single 3-element structure and replicate to all lanes of three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld3_dup_u8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld3_dup_u8(a: *const u8) -> uint8x8x3_t;

/// Load single 3-element structure and replicate to all lanes of three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld3_dup_u16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld3_dup_u16(a: *const u16) -> uint16x4x3_t;

/// Load single 3-element structure and replicate to all lanes of three registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld3_dup_u32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld3_dup_u32(a: *const u32) -> uint32x2x3_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L24173).
