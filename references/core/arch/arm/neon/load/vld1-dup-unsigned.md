# NEON `vld1_dup` for unsigned integers: load and broadcast

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vld1_dup`

```rust
/// Load one single-element structure and Replicate to all lanes (of one register).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1_dup_u16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1_dup_u16(ptr: *const u16) -> uint16x4_t;

/// Load one single-element structure and Replicate to all lanes (of one register).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1_dup_u32)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1_dup_u32(ptr: *const u32) -> uint32x2_t;

/// Load one single-element structure and Replicate to all lanes (of one register).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1_dup_u8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1_dup_u8(ptr: *const u8) -> uint8x8_t;

/// Load one single-element structure and Replicate to all lanes (of one register).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vld1_dup_u64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vld1_dup_u64(ptr: *const u64) -> uint64x1_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L18419).
