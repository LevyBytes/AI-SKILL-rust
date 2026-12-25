# `std::ffi::c_str::CString` struct, with its methods and its trait implementations

- Open when reading the declaration and main documentation of `CString`, a type representing an owned, C-compatible, nul-terminated string with no nul bytes in the middle. [`std::ffi::c_str::CString` struct](cstring-struct.md).
- Open when Rust text or bytes without a trailing zero are prepared for a C function, with or without a check for interior nul bytes. [`CString`: adding a terminator with `new`, `FromStr` and `from_vec_unchecked`](new-from-str-and-from-vec-unchecked.md).
- Open when a pointer that `into_raw` gave to C comes back, so that Rust frees the string. [`CString`: `from_raw`](from-raw.md).
- Open when ownership of a string passes to C code, which must hand the same pointer back later. [`CString`: `into_raw`](into-raw.md).
- Open when a C string should become a Rust string and invalid UTF-8 an error. [`CString`: conversion into `String` with `into_string` and `TryFrom`](into-string-and-try-from.md).
- Open when an owned `Vec<u8>` is needed, with or without the trailing nul. [`CString`: taking the buffer with `into_bytes` and `into_bytes_with_nul`](into-bytes-and-into-bytes-with-nul.md).
- Open when a `&[u8]` view is needed, with or without the trailing nul. [`CString`: borrowing the bytes with `as_bytes` and `as_bytes_with_nul`](as-bytes-and-as-bytes-with-nul.md).
- Open when an API takes `&CStr`, or a finished C string should be stored as `Box<CStr>`. [`CString`: as a `CStr` with `as_c_str` and `into_boxed_c_str`](as-c-str-and-into-boxed-c-str.md).
- Open when a byte vector already carries its terminator, and it should be checked or trusted. [`CString`: bytes that already end in nul with `from_vec_with_nul` and `from_vec_with_nul_unchecked`](from-vec-with-nul-and-unchecked-variant.md).
- Open when printing a C string with `{:?}` and invalid UTF-8 shows up as hex escapes. [`CString`: `Debug` output](impl-debug.md).
- Open when a C string gives up its bytes or its box, or is built from nonzero bytes, a box or a clone-on-write value. [`CString`: `From` conversions with `Vec<u8>`, `Vec<NonZero<u8>>`, `Box<CStr>` and `Cow<CStr>`](bytes-box-and-cow-conversions.md).
- Open when a C string is shared or wrapped, or a borrowed one is copied into an owned one. [`CString`: `From` into `Cow<CStr>`, `Arc<CStr>` and `Rc<CStr>`, and `From<&CStr>`](cow-arc-and-rc-conversions.md).
- Open when a `CString` should start out empty. [`CString` implementations of `Default`](impl-default.md).
- Open when a bound or conversion depends on which traits `CString` implements. [Traits implemented by `CString`](implemented-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
