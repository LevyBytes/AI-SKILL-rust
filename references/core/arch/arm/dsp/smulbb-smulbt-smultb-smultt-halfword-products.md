# Arm DSP `__smulbb`, `__smulbt`, `__smultb` and `__smultt`: 16-bit by 16-bit products

Arm DSP intrinsics, `std::arch::arm`. Nightly-only: `stdarch_arm_dsp`.

## `__smulbb`

```rust
/// Insert a SMULBB instruction
///
/// Returns the equivalent of a\[0\] * b\[0\]
/// where \[0\] is the lower 16 bits and \[1\] is the upper 16 bits.
pub unsafe fn __smulbb(a: i32, b: i32) -> i32;
```

## `__smultb`

```rust
/// Insert a SMULTB instruction
///
/// Returns the equivalent of a\[0\] * b\[1\]
/// where \[0\] is the lower 16 bits and \[1\] is the upper 16 bits.
pub unsafe fn __smultb(a: i32, b: i32) -> i32;
```

## `__smulbt`

```rust
/// Insert a SMULTB instruction
///
/// Returns the equivalent of a\[1\] * b\[0\]
/// where \[0\] is the lower 16 bits and \[1\] is the upper 16 bits.
pub unsafe fn __smulbt(a: i32, b: i32) -> i32;
```

## `__smultt`

```rust
/// Insert a SMULTT instruction
///
/// Returns the equivalent of a\[1\] * b\[1\]
/// where \[0\] is the lower 16 bits and \[1\] is the upper 16 bits.
pub unsafe fn __smultt(a: i32, b: i32) -> i32;
```

Source: [`dsp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm/dsp.rs#L77).
