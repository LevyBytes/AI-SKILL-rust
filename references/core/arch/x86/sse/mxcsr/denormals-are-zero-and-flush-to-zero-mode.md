# MXCSR denormals-are-zero/flush-to-zero mode with `_MM_GET_FLUSH_ZERO_MODE` and `_MM_SET_FLUSH_ZERO_MODE`

## Denormals-are-zero/Flush-to-zero Mode

If this bit is set, values that would be denormalized will be set to zero
instead. This is turned off by default.

You can read and enable/disable this mode via the helper functions
`_MM_GET_FLUSH_ZERO_MODE()` and `_MM_SET_FLUSH_ZERO_MODE()`:

```rust,ignore
_MM_SET_FLUSH_ZERO_MODE(_MM_FLUSH_ZERO_OFF); // turn off (default)
_MM_SET_FLUSH_ZERO_MODE(_MM_FLUSH_ZERO_ON); // turn on
```

[Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_setcsr)

## `MM_GET_FLUSH_ZERO_MODE`

```rust
/// See [`_mm_setcsr`](fn._mm_setcsr.html)
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_MM_GET_FLUSH_ZERO_MODE)
// Deprecated since 1.75.0: see `_mm_getcsr` documentation - use inline assembly instead
#[target_feature(enable = "sse")]
pub unsafe fn _MM_GET_FLUSH_ZERO_MODE() -> u32;
```

SSE intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0 unless an entry says otherwise.

## `MM_SET_FLUSH_ZERO_MODE`

```rust
/// See [`_mm_setcsr`](fn._mm_setcsr.html)
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_MM_SET_FLUSH_ZERO_MODE)
// Deprecated since 1.75.0: see `_mm_setcsr` documentation - use inline assembly instead
#[target_feature(enable = "sse")]
pub unsafe fn _MM_SET_FLUSH_ZERO_MODE(x: u32);
```

Source: [`sse.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse.rs#L1662).
