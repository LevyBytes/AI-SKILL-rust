# `std::ffi::CStr` struct, its methods and its errors

- Open when a string goes to or comes from C, including `c"..."` literals and the difference to `CString`. [`std::ffi::CStr` struct and the `core::ffi::c_str` module](cstr-struct.md).
- Open when C returned a `char*` and its validity, terminator and lifetime must be guaranteed before wrapping it. [`CStr`: `from_ptr`](from-ptr.md).
- Open when a buffer holds a C string that stops at the first nul, or no nul byte was found. [`CStr`: `from_bytes_until_nul` and `FromBytesUntilNulError`](from-bytes-until-nul.md).
- Open when a byte slice that ends in its only nul byte becomes a C string, checked or by promise. [`CStr`: `from_bytes_with_nul` and `from_bytes_with_nul_unchecked`](from-bytes-with-nul.md).
- Open when wrapping a byte slice fails because a nul byte is missing or in the middle. [`CStr`: `FromBytesWithNulError`](from-bytes-with-nul-error-enum.md).
- Open when a C function takes a `const char*`, or a pointer from a temporary `CString` dangles. [`CStr`: `as_ptr`](as-ptr.md).
- Open when the length of a C string without its terminator is needed, or a test for no content. [`CStr`: `count_bytes` and `is_empty`](count-bytes-and-is-empty.md).
- Open when the raw contents of a C string are read as a slice, without or with the terminator. [`CStr`: `to_bytes` and `to_bytes_with_nul`](to-bytes-and-to-bytes-with-nul.md).
- Open when a C string is read one byte at a time, without its terminator. [`CStr`: `bytes` and the `Bytes` iterator](bytes.md).
- Open when a C string should be used as Rust text and may not be valid UTF-8. [`CStr`: `to_str`](to-str.md).
- Open when a C string that may hold invalid UTF-8 goes into a message. [`CStr`: printing with `display`, its `Display` struct and `Debug`](display-and-debug.md).
- Open when a smart pointer or generic value should be turned explicitly into a plain C string reference. [`CStr`: `as_c_str`](as-c-str.md).
- Open when a bound, comparison or indexing of C strings must be checked. [Traits implemented by `CStr`](implemented-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
