# Arm `__ssat` and `__usat`: saturating an `i32` to a chosen bit width

Arm saturation intrinsics, `std::arch::arm`. Nightly-only: `stdarch_arm_sat`.

## `__ssat`

```rust
/// Saturates a 32-bit signed integer to a signed integer with a given
/// bit width.
pub unsafe fn __ssat(x: i32, const WIDTH: u32) -> i32;
```

## `__usat`

```rust
/// Saturates a 32-bit signed integer to an unsigned integer with a given
/// bit width.
pub unsafe fn __usat(x: i32, const WIDTH: u32) -> u32;
```

Source: [`sat.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm/sat.rs#L14).
