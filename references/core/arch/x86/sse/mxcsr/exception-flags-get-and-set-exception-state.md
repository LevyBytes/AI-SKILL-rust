# MXCSR exception flags `_MM_EXCEPT_*` with `_MM_GET_EXCEPTION_STATE` and `_MM_SET_EXCEPTION_STATE`

## Exception Flags

* `_MM_EXCEPT_INVALID`: An invalid operation was performed (e.g., dividing
  Infinity by Infinity).

* `_MM_EXCEPT_DENORM`: An operation attempted to operate on a denormalized
  number. Mainly this can cause loss of precision.

* `_MM_EXCEPT_DIV_ZERO`: Division by zero occurred.

* `_MM_EXCEPT_OVERFLOW`: A numeric overflow exception occurred, i.e., a
  result was too large to be represented (e.g., an `f32` with absolute
  value greater than `2^128`).

* `_MM_EXCEPT_UNDERFLOW`: A numeric underflow exception occurred, i.e., a
  result was too small to be represented in a normalized way (e.g., an
  `f32` with absolute value smaller than `2^-126`.)

* `_MM_EXCEPT_INEXACT`: An inexact-result exception occurred (a.k.a.
  precision exception). This means some precision was lost due to rounding.
  For example, the fraction `1/3` cannot be represented accurately in a
  32 or 64 bit float and computing it would cause this exception to be
  raised. Precision exceptions are very common, so they are usually masked.

Exception flags can be read and set using the convenience functions
`_MM_GET_EXCEPTION_STATE` and `_MM_SET_EXCEPTION_STATE`. For example, to
check if an operation caused some overflow:

```rust,ignore
_MM_SET_EXCEPTION_STATE(0); // clear all exception flags
                            // perform calculations
if _MM_GET_EXCEPTION_STATE() & _MM_EXCEPT_OVERFLOW != 0 {
    // handle overflow
}
```

## `MM_GET_EXCEPTION_STATE`

```rust
/// See [`_mm_setcsr`](fn._mm_setcsr.html)
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_MM_GET_EXCEPTION_STATE)
// Deprecated since 1.75.0: see `_mm_getcsr` documentation - use inline assembly instead
#[target_feature(enable = "sse")]
pub unsafe fn _MM_GET_EXCEPTION_STATE() -> u32;
```

SSE intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0 unless an entry says otherwise.

## `MM_SET_EXCEPTION_STATE`

```rust
/// See [`_mm_setcsr`](fn._mm_setcsr.html)
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_MM_SET_EXCEPTION_STATE)
// Deprecated since 1.75.0: see `_mm_setcsr` documentation - use inline assembly instead
#[target_feature(enable = "sse")]
pub unsafe fn _MM_SET_EXCEPTION_STATE(x: u32);
```

Source: [`sse.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse.rs#L1662).
