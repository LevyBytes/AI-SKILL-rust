# `std::os::windows::ffi` module

- Open when a Windows string may hold unpaired surrogates, or `WCHAR` data must pass through Rust unchanged. [`std::os::windows::ffi` module: ill-formed UTF-16 and lossless round trips](ffi-module.md).
- Open when a `u16` buffer filled by a Windows API must become an `OsString`. [`std::os::windows::ffi::OsStringExt`: `from_wide`](os-string-ext-trait.md).
- Open when a path or string must be passed to a Windows API as UTF-16, and the null terminator must be added by hand. [`std::os::windows::ffi::OsStrExt`: `encode_wide` and the `EncodeWide` iterator](os-str-ext-trait-and-encode-wide.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
