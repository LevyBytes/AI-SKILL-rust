# `alloc::ffi::c_str` module

- Open when working with `CString`, a type representing an owned, C-compatible, nul-terminated string with no nul bytes in the middle. [`std::ffi::c_str::CString` struct, with its methods and its trait implementations](cstring-struct/INDEX.md).
- Open when choosing what to use from `alloc::ffi::c_str`: `CString` and its related types. [`alloc::ffi::c_str` module](c-str-module.md).
- Open when `CString::new` failed on an interior nul byte, and its position or the original bytes are needed. [`std::ffi::c_str::NulError` struct](nul-error-struct.md).
- Open when `CString::from_vec_with_nul` failed and the rejected bytes are needed. [`std::ffi::c_str::FromVecWithNulError` struct](from-vec-with-nul-error-struct.md).
- Open when `CString::into_string` failed, and the original C string or the UTF-8 error is needed. [`std::ffi::c_str::IntoStringError` struct](into-string-error-struct.md).
- Open when a `CStr` should become text and invalid UTF-8 may be replaced. [`CStr`: `to_string_lossy`](to-string-lossy.md).
- Open when a `Box<CStr>` becomes an owned `CString` without copying. [`CStr`: `into_c_string`](into-c-string.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
