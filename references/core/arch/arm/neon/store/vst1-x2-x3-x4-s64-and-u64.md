# NEON `vst1_s64` and `vst1_u64` as `x2`, `x3` and `x4`: storing two to four D registers

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vst1_s64_x2`, `vst1_s64_x3` and `vst1_s64_x4`

```rust
/// Store multiple single-element structures from one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1_s64_x2)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1_s64_x2(a: *mut i64, b: int64x1x2_t);

/// Store multiple single-element structures from one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1_s64_x3)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1_s64_x3(a: *mut i64, b: int64x1x3_t);

/// Store multiple single-element structures from one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1_s64_x4)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1_s64_x4(a: *mut i64, b: int64x1x4_t);
```

## `vst1_u64_x2`, `vst1_u64_x3` and `vst1_u64_x4`

```rust
/// Store multiple single-element structures to one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1_u64_x2)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1_u64_x2(a: *mut u64, b: uint64x1x2_t);

/// Store multiple single-element structures to one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1_u64_x3)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1_u64_x3(a: *mut u64, b: uint64x1x3_t);

/// Store multiple single-element structures to one, two, three, or four registers
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vst1_u64_x4)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vst1_u64_x4(a: *mut u64, b: uint64x1x4_t);
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L59440).
