# Armv6 SIMD32 `__smuad` and `__smuadx`: two halfword products added

Armv6 SIMD32 intrinsics, `std::arch::arm`. Nightly-only: `stdarch_arm_dsp`.

## `__smuad`

```rust
/// Signed Dual Multiply Add.
///
/// Returns the equivalent of
///
/// res = a\[0\] * b\[0\] + a\[1\] * b\[1\]
///
/// and sets the Q flag if overflow occurs on the addition.
pub unsafe fn __smuad(a: int16x2_t, b: int16x2_t) -> i32;
```

## `__smuadx`

```rust
/// Signed Dual Multiply Add Reversed.
///
/// Returns the equivalent of
///
/// res = a\[0\] * b\[1\] + a\[1\] * b\[0\]
///
/// and sets the Q flag if overflow occurs on the addition.
pub unsafe fn __smuadx(a: int16x2_t, b: int16x2_t) -> i32;
```

Source: [`simd32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm/simd32.rs#L429).
