# `std::ffi` module

- Open when text goes to or comes from a C function or the operating system and its type must be picked. [`std::ffi` module: choosing between `CString`, `CStr`, `OsString` and `OsStr`](choosing-a-string-type.md).
- Open when encodings, character sizes, nul terminators or inner nul bytes matter when text crosses into C. [`std::ffi` module: how C strings differ from Rust strings](c-strings-compared-with-rust-strings.md).
- Open when an `OsStr` or `OsString` must become bytes or UTF-16 and the right extension trait is wanted. [`std::ffi` module: converting OS strings on Unix, Windows and other platforms](converting-os-strings-by-platform.md).
- Open when a file name, argument or environment value is held as `OsStr` or `OsString`. [`std::ffi::os_str` module](os-str/INDEX.md).
- Open when an item of `std::ffi` is not listed here because `core` defines it, such as `std::ffi::CStr`, `std::ffi::c_void` and `std::ffi::VaArgSafe`. [`core::ffi`](../../core/ffi/INDEX.md).
- Open when looking for the path under which `std` re-exports the types related to `CStr` and `CString`. [`std::ffi::c_str` module](c-str-module.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
