# `std::os::windows::fs::MetadataExt` trait

`std::os::windows::fs::MetadataExt`.

```rust
pub trait MetadataExt
```

Stable since 1.1.0.

Windows-specific extensions to [`fs::Metadata`](../../../../fs/metadata-struct/metadata-struct.md).

The data members that this trait exposes correspond to the members
of the [`BY_HANDLE_FILE_INFORMATION`](https://docs.microsoft.com/windows/win32/api/fileapi/ns-fileapi-by_handle_file_information) structure.

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/fs.rs#L562).
