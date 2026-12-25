# MXCSR masking flags `_MM_MASK_*` with `_MM_GET_EXCEPTION_MASK` and `_MM_SET_EXCEPTION_MASK`

## Masking Flags

There is one masking flag for each exception flag: `_MM_MASK_INVALID`,
`_MM_MASK_DENORM`, `_MM_MASK_DIV_ZERO`, `_MM_MASK_OVERFLOW`,
`_MM_MASK_UNDERFLOW`, `_MM_MASK_INEXACT`.

A single masking bit can be set via

```rust,ignore
_MM_SET_EXCEPTION_MASK(_MM_MASK_UNDERFLOW);
```

However, since mask bits are by default all set to 1, it is more common to
want to *disable* certain bits. For example, to unmask the underflow
exception, use:

```rust,ignore
_mm_setcsr(_mm_getcsr() & !_MM_MASK_UNDERFLOW); // unmask underflow
exception
```

Warning: an unmasked exception will cause an exception handler to be
called.
The standard handler will simply terminate the process. So, in this case
any underflow exception would terminate the current process with something
like `signal: 8, SIGFPE: erroneous arithmetic operation`.

## `MM_GET_EXCEPTION_MASK`

```rust
/// See [`_mm_setcsr`](fn._mm_setcsr.html)
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_MM_GET_EXCEPTION_MASK)
// Deprecated since 1.75.0: see `_mm_getcsr` documentation - use inline assembly instead
#[target_feature(enable = "sse")]
pub unsafe fn _MM_GET_EXCEPTION_MASK() -> u32;
```

SSE intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0 unless an entry says otherwise.

## `MM_SET_EXCEPTION_MASK`

```rust
/// See [`_mm_setcsr`](fn._mm_setcsr.html)
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_MM_SET_EXCEPTION_MASK)
// Deprecated since 1.75.0: see `_mm_setcsr` documentation - use inline assembly instead
#[target_feature(enable = "sse")]
pub unsafe fn _MM_SET_EXCEPTION_MASK(x: u32);
```

Source: [`sse.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse.rs#L1662).
