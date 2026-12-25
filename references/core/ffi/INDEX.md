# `core::ffi` module: C types, C strings and variadic arguments

- Open when a binding to C code needs Rust types that match the C ones on every platform. [`core::ffi` module](ffi-module.md).
- Open when a string passes between Rust and C and must be wrapped, converted or printed. [`std::ffi::CStr` struct, its methods and its errors](cstr-struct/INDEX.md).
- Open when a foreign function takes C characters and it matters whether they are `i8` or `u8`. [`core::ffi`: `c_char`, `c_schar` and `c_uchar`](c-char-c-schar-and-c-uchar.md).
- Open when a binding declares a C `short` or `int` argument, field or return value. [`core::ffi`: `c_short`, `c_ushort`, `c_int` and `c_uint`](c-short-and-c-int-types.md).
- Open when a binding declares a C `long`, which many Linux systems and Windows size differently, or a `long long`. [`core::ffi`: `c_long`, `c_ulong`, `c_longlong` and `c_ulonglong`](c-long-and-c-longlong-types.md).
- Open when a binding passes C floating-point values. [`core::ffi`: `c_float` and `c_double`](c-float-and-c-double.md).
- Open when a binding passes a C buffer length, a signed byte count or a pointer difference. [`core::ffi`: `c_size_t`, `c_ssize_t` and `c_ptrdiff_t`](c-size-t-c-ssize-t-and-c-ptrdiff-t.md).
- Open when a binding takes or returns `void*`, or models a pointer to an opaque C type. [`std::ffi::c_void` enum](c-void-enum.md).
- Open when a variadic C function is written in Rust and reads its arguments. [`std::ffi::VaList` struct and its methods](va-list-struct/INDEX.md).
- Open when reading a variadic argument fails to compile, or checking which types C promotes before the call. [`std::ffi::VaArgSafe` trait](va-arg-safe-trait.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
