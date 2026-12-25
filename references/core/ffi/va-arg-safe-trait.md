# `std::ffi::VaArgSafe` trait

```rust
pub unsafe trait VaArgSafe
```

`std::ffi::VaArgSafe`, also `core::ffi::VaArgSafe`. Nightly-only: `c_variadic_va_arg_safe`.

Types that are valid to read using [`VaList::next_arg`](va-list-struct/next-arg.md).

This trait is implemented for primitive types that have a variable argument application-binary
interface (ABI) on the current platform. It is always implemented for:

- [`c_int`](c-short-and-c-int-types.md), [`c_long`](c-long-and-c-longlong-types.md) and [`c_longlong`](c-long-and-c-longlong-types.md)
- [`c_uint`](c-short-and-c-int-types.md), [`c_ulong`](c-long-and-c-longlong-types.md) and [`c_ulonglong`](c-long-and-c-longlong-types.md)
- [`c_double`](c-float-and-c-double.md)
- `*const T` and `*mut T`

Implementations for e.g. `i32` or `usize` shouldn't be relied upon directly,
because they may not be available on all platforms.

## Safety

When C passes variable arguments, signed integers smaller than [`c_int`](c-short-and-c-int-types.md) are promoted
to [`c_int`](c-short-and-c-int-types.md), unsigned integers smaller than [`c_uint`](c-short-and-c-int-types.md) are promoted to [`c_uint`](c-short-and-c-int-types.md),
and [`c_float`](c-float-and-c-double.md) is promoted to [`c_double`](c-float-and-c-double.md). Implementing this trait for types that are
subject to this promotion rule is invalid.

This trait is only implemented for 128-bit integers when the platform defines the `__int128`
type.

Source: [`va_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ffi/va_list.rs#L313).
