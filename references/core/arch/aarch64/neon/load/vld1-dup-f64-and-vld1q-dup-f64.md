# AArch64 NEON `vld1_dup_f64` and `vld1q_dup_f64`: load and broadcast

AArch64 NEON lane and copy intrinsics, `std::arch::aarch64`. Stable since 1.59.0.

## `vld1_dup`

```rust
/// Load multiple single-element structures to one, two, three, or four registers
#[target_feature(enable = "neon")]
pub unsafe fn vld1_dup_f64(ptr: *const f64) -> float64x1_t;
```

## `vld1q_dup`

```rust
/// Load multiple single-element structures to one, two, three, or four registers
#[target_feature(enable = "neon")]
pub unsafe fn vld1q_dup_f64(ptr: *const f64) -> float64x2_t;
```

Source: [`neon`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/mod.rs#L101).
