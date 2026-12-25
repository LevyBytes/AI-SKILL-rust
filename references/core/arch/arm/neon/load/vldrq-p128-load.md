# NEON `vldrq_p128`: loading a 128-bit polynomial

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vldr`

```rust
/// Store SIMD&FP register (immediate offset)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vldrq_p128)
/// ## Safety
///   * Neon intrinsic unsafe
#[target_feature(enable = "neon")]
pub unsafe fn vldrq_p128(a: *const u128) -> u128;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L27675).
