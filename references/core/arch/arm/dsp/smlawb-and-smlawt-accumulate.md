# Arm DSP `__smlawb` and `__smlawt`: word by halfword multiply-accumulate

Arm DSP intrinsics, `std::arch::arm`. Nightly-only: `stdarch_arm_dsp`.

## `__smlawb`

```rust
/// Insert a SMLAWB instruction
///
/// Returns the equivalent of (a * b\[0\] + (c << 16)) >> 16
/// where \[0\] is the lower 16 bits and \[1\] is the upper 16 bits.
/// Sets the Q flag if overflow occurs on the addition.
pub unsafe fn __smlawb(a: i32, b: i32, c: i32) -> i32;
```

## `__smlawt`

```rust
/// Insert a SMLAWT instruction
///
/// Returns the equivalent of (a * b\[1\] + (c << 16)) >> 16
/// where \[0\] is the lower 16 bits and \[1\] is the upper 16 bits.
/// Sets the Q flag if overflow occurs on the addition.
pub unsafe fn __smlawt(a: i32, b: i32, c: i32) -> i32;
```

Source: [`dsp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm/dsp.rs#L227).
