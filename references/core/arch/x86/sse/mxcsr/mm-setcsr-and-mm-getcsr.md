# `_mm_setcsr` and `_mm_getcsr`: writing and reading the MXCSR register

## `core::arch::x86::_mm_setcsr`

```rust
#[target_feature(enable = "sse")]
pub unsafe fn _mm_setcsr(val: u32)
```

`core::arch::x86::_mm_setcsr`, also `core::arch::x86_64::_mm_setcsr`. Stable since 1.27.0. Deprecated since 1.75.0: see `_mm_setcsr` documentation - use inline assembly instead.

Sets the MXCSR register with the 32-bit unsigned integer value.

This register controls how SIMD instructions handle floating point
operations. Modifying this register only affects the current thread.

It contains several groups of flags:

* *Exception flags* report which exceptions occurred since last they were reset.

* *Masking flags* can be used to mask (ignore) certain exceptions. By default
  these flags are all set to 1, so all exceptions are masked. When
  an exception is masked, the processor simply sets the exception flag and
  continues the operation. If the exception is unmasked, the flag is also set
  but additionally an exception handler is invoked.

* *Rounding mode flags* control the rounding mode of floating point
  instructions.

* The *denormals-are-zero mode flag* turns all numbers which would be
  denormalized (exponent bits are all zeros) into zeros.

Note that modifying the masking flags, rounding mode, or denormals-are-zero mode flags leads to
**immediate Undefined Behavior**: Rust assumes that these are always in their default state and
will optimize accordingly. This even applies when the register is altered and later reset to its
original value without any floating-point operations appearing in the source code between those
operations (since floating-point operations appearing earlier or later can be reordered).

If you need to perform some floating-point operations under a different masking flags, rounding
mode, or denormals-are-zero mode, use an inline assembly block and make sure to restore the
original MXCSR register state before the end of the block.

## `getcsr`

```rust
/// Gets the unsigned 32-bit value of the MXCSR control and status register.
///
/// Note that Rust makes no guarantees whatsoever about the contents of this register: Rust
/// floating-point operations may or may not result in this register getting updated with exception
/// state, and the register can change between two invocations of this function even when no
/// floating-point operations appear in the source code (since floating-point operations appearing
/// earlier or later can be reordered).
///
/// If you need to perform some floating-point operations and check whether they raised an
/// exception, use an inline assembly block for the entire sequence of operations.
///
/// For more info see [`_mm_setcsr`](fn._mm_setcsr.html)
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_getcsr)
// Deprecated since 1.75.0: see `_mm_getcsr` documentation - use inline assembly instead
#[target_feature(enable = "sse")]
pub unsafe fn _mm_getcsr() -> u32;
```

SSE intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0 unless an entry says otherwise.

Source: [`sse.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse.rs#L1662).
