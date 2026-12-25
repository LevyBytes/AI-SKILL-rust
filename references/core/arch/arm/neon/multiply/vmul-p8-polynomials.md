# NEON `vmul_p8` and `vmulq_p8`: polynomial multiply

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmul`

```rust
/// Polynomial multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmul_p8)
#[target_feature(enable = "neon")]
pub fn vmul_p8(a: poly8x8_t, b: poly8x8_t) -> poly8x8_t;

/// Polynomial multiply
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmulq_p8)
#[target_feature(enable = "neon")]
pub fn vmulq_p8(a: poly8x16_t, b: poly8x16_t) -> poly8x16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L33130).
