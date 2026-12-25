# NEON `vld4_dup` for unsigned integers: one structure to all lanes

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vld4_dup`

```rust
/// Load single 4-element structure and replicate to all lanes of four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld4_dup_u64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld4_dup_u64(a: *const u64) -> uint64x1x4_t;

/// Load single 4-element structure and replicate to all lanes of four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld4_dup_u8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld4_dup_u8(a: *const u8) -> uint8x8x4_t;

/// Load single 4-element structure and replicate to all lanes of four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld4_dup_u16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld4_dup_u16(a: *const u16) -> uint16x4x4_t;

/// Load single 4-element structure and replicate to all lanes of four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld4_dup_u32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld4_dup_u32(a: *const u32) -> uint32x2x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L26128).
