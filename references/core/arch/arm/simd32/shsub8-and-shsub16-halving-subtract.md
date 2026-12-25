# Armv6 SIMD32 `__shsub8` and `__shsub16`: halving packed subtraction

Armv6 SIMD32 intrinsics, `std::arch::arm`. Nightly-only: `stdarch_arm_dsp`.

## `__shsub8`

```rust
/// Signed halving parallel byte-wise subtraction.
///
/// Returns the 8-bit signed equivalent of
///
/// res\[0\] = (a\[0\] - b\[0\]) / 2
/// res\[1\] = (a\[1\] - b\[1\]) / 2
/// res\[2\] = (a\[2\] - b\[2\]) / 2
/// res\[3\] = (a\[3\] - b\[3\]) / 2
pub unsafe fn __shsub8(a: int8x4_t, b: int8x4_t) -> int8x4_t;
```

## `__shsub16`

```rust
/// Signed halving parallel halfword-wise subtraction.
///
/// Returns the 16-bit signed equivalent of
///
/// res\[0\] = (a\[0\] - b\[0\]) / 2
/// res\[1\] = (a\[1\] - b\[1\]) / 2
pub unsafe fn __shsub16(a: int16x2_t, b: int16x2_t) -> int16x2_t;
```

Source: [`simd32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm/simd32.rs#L366).
