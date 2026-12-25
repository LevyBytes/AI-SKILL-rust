# `std::os::raw` module

- Open when choosing between this module and `core::ffi` for C types. [`std::os::raw` module](raw-module.md).
- Open when a C signature uses `char`, or C strings are passed as pointers and Rust's own `char` does not fit. [`std::os::raw`: `c_char`, `c_schar` and `c_uchar`](c-char-types.md).
- Open when matching C's `short`, `int` and their unsigned forms in an `extern` declaration. [`std::os::raw`: `c_short`, `c_ushort`, `c_int` and `c_uint`](c-short-and-c-int-types.md).
- Open when matching C's `long`, which is `i32` on some platforms and `i64` on others, or `long long`. [`std::os::raw`: `c_long`, `c_ulong`, `c_longlong` and `c_ulonglong`](c-long-and-c-longlong-types.md).
- Open when matching C's floating point types in an `extern` declaration. [`std::os::raw`: `c_float` and `c_double`](c-float-and-c-double-types.md).
- Open when a C interface passes `void *` or an opaque pointer. [`std::os::raw::c_void` type alias](c-void-type.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
