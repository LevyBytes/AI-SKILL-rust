# `std::os::windows::fs::MetadataExt`: `change_time`

```rust
fn change_time(&self) -> Option<u64>
```

Required. Nightly-only: `windows_change_time`.

Returns the value of the `ChangeTime` fields of this metadata.

`ChangeTime` is the last time file metadata was changed, such as
renames, attributes, etc.

This will return `None` if `Metadata` instance was created from a call to
`DirEntry::metadata` or if the `target_vendor` is outside the current platform
support for this api.

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/fs.rs#L747).
