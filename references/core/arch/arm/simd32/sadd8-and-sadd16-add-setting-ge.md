# Armv6 SIMD32 `__sadd8` and `__sadd16`: packed addition that sets the GE flags

Armv6 SIMD32 intrinsics, `std::arch::arm`. Nightly-only: `stdarch_arm_dsp`.

## `__sadd8`

```rust
/// Returns the 8-bit signed saturated equivalent of
///
/// res\[0\] = a\[0\] + b\[1\]
/// res\[1\] = a\[1\] + b\[0\]
/// res\[2\] = a\[2\] + b\[2\]
/// res\[3\] = a\[3\] + b\[3\]
///
/// and the GE bits of the APSR are set.
pub unsafe fn __sadd8(a: int8x4_t, b: int8x4_t) -> int8x4_t;
```

## `__sadd16`

```rust
/// Returns the 16-bit signed saturated equivalent of
///
/// res\[0\] = a\[0\] + b\[1\]
/// res\[1\] = a\[1\] + b\[0\]
///
/// and the GE bits of the APSR are set.
pub unsafe fn __sadd16(a: int16x2_t, b: int16x2_t) -> int16x2_t;
```

Source: [`simd32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm/simd32.rs#L269).
