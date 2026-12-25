# Arm DSP `__qadd`, `__qsub` and `__qdbl`: saturating 32-bit arithmetic

Arm DSP intrinsics, `std::arch::arm`. Nightly-only: `stdarch_arm_dsp`.

## `__qadd`

```rust
/// Signed saturating addition
///
/// Returns the 32-bit saturating signed equivalent of a + b.
/// Sets the Q flag if saturation occurs.
pub unsafe fn __qadd(a: i32, b: i32) -> i32;
```

## `__qsub`

```rust
/// Signed saturating subtraction
///
/// Returns the 32-bit saturating signed equivalent of a - b.
/// Sets the Q flag if saturation occurs.
pub unsafe fn __qsub(a: i32, b: i32) -> i32;
```

## `__qdbl`

```rust
/// Insert a QADD instruction
///
/// Returns the 32-bit saturating signed equivalent of a + a
/// Sets the Q flag if saturation occurs.
pub unsafe fn __qdbl(a: i32) -> i32;
```

Source: [`dsp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm/dsp.rs#L145).
