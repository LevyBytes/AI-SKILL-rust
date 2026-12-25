# Armv6 SIMD32 `__qadd8` and `__qadd16`: saturating packed addition

Armv6 SIMD32 intrinsics, `std::arch::arm`. Nightly-only: `stdarch_arm_dsp`.

## `__qadd8`

```rust
/// Saturating four 8-bit integer additions
///
/// Returns the 8-bit signed equivalent of
///
/// res\[0\] = a\[0\] + b\[0\]
/// res\[1\] = a\[1\] + b\[1\]
/// res\[2\] = a\[2\] + b\[2\]
/// res\[3\] = a\[3\] + b\[3\]
pub unsafe fn __qadd8(a: int8x4_t, b: int8x4_t) -> int8x4_t;
```

## `__qadd16`

```rust
/// Saturating two 16-bit integer additions
///
/// Returns the 16-bit signed equivalent of
///
/// res\[0\] = a\[0\] + b\[0\]
/// res\[1\] = a\[1\] + b\[1\]
pub unsafe fn __qadd16(a: int16x2_t, b: int16x2_t) -> int16x2_t;
```

Source: [`simd32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm/simd32.rs#L178).
