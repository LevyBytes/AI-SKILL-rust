# MXCSR rounding mode `_MM_ROUND_*` with `_MM_GET_ROUNDING_MODE` and `_MM_SET_ROUNDING_MODE`

## Rounding Mode

The rounding mode is describe using two bits. It can be read and set using
the convenience wrappers `_MM_GET_ROUNDING_MODE()` and
`_MM_SET_ROUNDING_MODE(mode)`.

The rounding modes are:

* `_MM_ROUND_NEAREST`: (default) Round to closest to the infinite precision
  value. If two values are equally close, round to even (i.e., least
  significant bit will be zero).

* `_MM_ROUND_DOWN`: Round toward negative Infinity.

* `_MM_ROUND_UP`: Round toward positive Infinity.

* `_MM_ROUND_TOWARD_ZERO`: Round towards zero (truncate).

Example:

```rust,ignore
_MM_SET_ROUNDING_MODE(_MM_ROUND_DOWN)
```

## `MM_GET_ROUNDING_MODE`

```rust
/// See [`_mm_setcsr`](fn._mm_setcsr.html)
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_MM_GET_ROUNDING_MODE)
// Deprecated since 1.75.0: see `_mm_getcsr` documentation - use inline assembly instead
#[target_feature(enable = "sse")]
pub unsafe fn _MM_GET_ROUNDING_MODE() -> u32;
```

SSE intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0 unless an entry says otherwise.

## `MM_SET_ROUNDING_MODE`

```rust
/// See [`_mm_setcsr`](fn._mm_setcsr.html)
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_MM_SET_ROUNDING_MODE)
// Deprecated since 1.75.0: see `_mm_setcsr` documentation - use inline assembly instead
#[target_feature(enable = "sse")]
pub unsafe fn _MM_SET_ROUNDING_MODE(x: u32);
```

Source: [`sse.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse.rs#L1662).
