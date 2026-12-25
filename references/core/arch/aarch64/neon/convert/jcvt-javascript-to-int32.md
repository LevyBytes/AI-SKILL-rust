# AArch64 `__jcvt`: the JavaScript conversion of `f64` to `i32`

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `__jcvt`

```rust
/// Floating-point JavaScript convert to signed fixed-point, rounding toward zero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/__jcvt)
// Stable since 1.95.0
#[target_feature(enable = "jsconv")]
pub fn __jcvt(a: f64) -> i32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L53).
