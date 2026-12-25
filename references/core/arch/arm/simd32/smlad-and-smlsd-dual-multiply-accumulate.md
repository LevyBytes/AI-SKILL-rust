# Armv6 SIMD32 `__smlad` and `__smlsd`: dual multiply with accumulation

Armv6 SIMD32 intrinsics, `std::arch::arm`. Nightly-only: `stdarch_arm_dsp`.

## `__smlad`

```rust
/// Dual 16-bit Signed Multiply with Addition of products
/// and 32-bit accumulation.
///
/// Returns the 16-bit signed equivalent of
/// res = a\[0\] * b\[0\] + a\[1\] * b\[1\] + c
pub unsafe fn __smlad(a: int16x2_t, b: int16x2_t, c: i32) -> i32;
```

## `__smlsd`

```rust
/// Dual 16-bit Signed Multiply with Subtraction  of products
/// and 32-bit accumulation and overflow detection.
///
/// Returns the 16-bit signed equivalent of
/// res = a\[0\] * b\[0\] - a\[1\] * b\[1\] + c
pub unsafe fn __smlsd(a: int16x2_t, b: int16x2_t, c: i32) -> i32;
```

Source: [`simd32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm/simd32.rs#L281).
