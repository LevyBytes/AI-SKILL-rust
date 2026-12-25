# Arm DSP `__smlabb`, `__smlabt`, `__smlatb` and `__smlatt`: halfword multiply-accumulate

Arm DSP intrinsics, `std::arch::arm`. Nightly-only: `stdarch_arm_dsp`.

## `__smlabb`

```rust
/// Insert a SMLABB instruction
///
/// Returns the equivalent of a\[0\] * b\[0\] + c
/// where \[0\] is the lower 16 bits and \[1\] is the upper 16 bits.
/// Sets the Q flag if overflow occurs on the addition.
pub unsafe fn __smlabb(a: i32, b: i32, c: i32) -> i32;
```

## `__smlabt`

```rust
/// Insert a SMLABT instruction
///
/// Returns the equivalent of a\[0\] * b\[1\] + c
/// where \[0\] is the lower 16 bits and \[1\] is the upper 16 bits.
/// Sets the Q flag if overflow occurs on the addition.
pub unsafe fn __smlabt(a: i32, b: i32, c: i32) -> i32;
```

## `__smlatb`

```rust
/// Insert a SMLATB instruction
///
/// Returns the equivalent of a\[1\] * b\[0\] + c
/// where \[0\] is the lower 16 bits and \[1\] is the upper 16 bits.
/// Sets the Q flag if overflow occurs on the addition.
pub unsafe fn __smlatb(a: i32, b: i32, c: i32) -> i32;
```

## `__smlatt`

```rust
/// Insert a SMLATT instruction
///
/// Returns the equivalent of a\[1\] * b\[1\] + c
/// where \[0\] is the lower 16 bits and \[1\] is the upper 16 bits.
/// Sets the Q flag if overflow occurs on the addition.
pub unsafe fn __smlatt(a: i32, b: i32, c: i32) -> i32;
```

Source: [`dsp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm/dsp.rs#L179).
