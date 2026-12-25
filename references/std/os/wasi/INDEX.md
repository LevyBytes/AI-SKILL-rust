# `std::os::wasi` module

- Open when files on WASI need metadata fields, open flags, symbolic links or reads at an offset. [`std::os::wasi::fs` module](fs/INDEX.md).
- Open when deciding what to import for WASI-only extension methods such as `as_raw_fd`. [`std::os::wasi` module, its `prelude` and `io`](module-prelude-and-io.md).
- Open when a file name or argument on WASI must be converted from or to bytes with `from_bytes`, `as_bytes`, `from_vec` or `into_vec`. [`std::os::wasi::ffi`: `OsStrExt` and `OsStringExt`](os-str-ext-and-os-string-ext-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
