# AArch64 NEON `vst1` and `vst1q` for `p8`, `p16` and `p64`: storing one register

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vst1`

```rust
/// Store multiple single-element structures from one, two, three, or four registers.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1_p8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1_p8(ptr: *mut u8, a: poly8x8_t);

/// Store multiple single-element structures from one, two, three, or four registers.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1_p16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1_p16(ptr: *mut u16, a: poly16x4_t);

/// Store multiple single-element structures from one, two, three, or four registers.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1_p64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon,aes")]
pub unsafe fn vst1_p64(ptr: *mut u64, a: poly64x1_t);
```

## `vst1q`

```rust
/// Store multiple single-element structures from one, two, three, or four registers.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_p8)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1q_p8(ptr: *mut u8, a: poly8x16_t);

/// Store multiple single-element structures from one, two, three, or four registers.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_p16)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1q_p16(ptr: *mut u16, a: poly16x8_t);

/// Store multiple single-element structures from one, two, three, or four registers.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1q_p64)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon,aes")]
pub unsafe fn vst1q_p64(ptr: *mut u64, a: poly64x2_t);
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L24890).
