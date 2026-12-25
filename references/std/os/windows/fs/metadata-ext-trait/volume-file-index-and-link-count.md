# `std::os::windows::fs::MetadataExt`: `volume_serial_number`, `file_index` and `number_of_links`

## `volume_serial_number`

```rust
fn volume_serial_number(&self) -> Option<u32>
```

Required. Nightly-only: `windows_by_handle`.

Returns the value of the `dwVolumeSerialNumber` field of this
metadata.

This will return `None` if the `Metadata` instance was created from a
call to `DirEntry::metadata`. If this `Metadata` was created by using
`fs::metadata` or `File::metadata`, then this will return `Some`.

## `number_of_links`

```rust
fn number_of_links(&self) -> Option<u32>
```

Required. Nightly-only: `windows_by_handle`.

Returns the value of the `nNumberOfLinks` field of this
metadata.

This will return `None` if the `Metadata` instance was created from a
call to `DirEntry::metadata`. If this `Metadata` was created by using
`fs::metadata` or `File::metadata`, then this will return `Some`.

## `file_index`

```rust
fn file_index(&self) -> Option<u64>
```

Required. Nightly-only: `windows_by_handle`.

Returns the value of the `nFileIndex` fields of this
metadata.

This will return `None` if the `Metadata` instance was created from a
call to `DirEntry::metadata`. If this `Metadata` was created by using
`fs::metadata` or `File::metadata`, then this will return `Some`.

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/fs.rs#L718).
