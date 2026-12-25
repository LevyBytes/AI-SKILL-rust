# Armv6 SIMD32 `__qasx`, `__qsax` and `__sasx`: adding one halfword and subtracting the other

Armv6 SIMD32 intrinsics, `std::arch::arm`. Nightly-only: `stdarch_arm_dsp`.

## `__qasx`

```rust
/// Returns the 16-bit signed saturated equivalent of
///
/// res\[0\] = a\[0\] - b\[1\]
/// res\[1\] = a\[1\] + b\[0\]
pub unsafe fn __qasx(a: int16x2_t, b: int16x2_t) -> int16x2_t;
```

## `__qsax`

```rust
/// Returns the 16-bit signed saturated equivalent of
///
/// res\[0\] = a\[0\] + b\[1\]
/// res\[1\] = a\[1\] - b\[0\]
pub unsafe fn __qsax(a: int16x2_t, b: int16x2_t) -> int16x2_t;
```

## `__sasx`

```rust
/// Returns the 16-bit signed equivalent of
///
/// res\[0\] = a\[0\] - b\[1\]
/// res\[1\] = a\[1\] + b\[0\]
///
/// and the GE bits of the APSR are set.
pub unsafe fn __sasx(a: int16x2_t, b: int16x2_t) -> int16x2_t;
```

Source: [`simd32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm/simd32.rs#L230).
