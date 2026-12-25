# `std::os::windows::fs::FileTypeExt`: `is_symlink_dir` and `is_symlink_file`

```rust
pub trait FileTypeExt
```

`std::os::windows::fs::FileTypeExt`. Stable since 1.64.0.

Windows-specific extensions to [`fs::FileType`](../../../fs/file-type-struct/file-type-struct.md).

On Windows, a symbolic link knows whether it is a file or directory.

## `is_symlink_dir`

```rust
fn is_symlink_dir(&self) -> bool
```

Required. Stable since 1.64.0.

Returns `true` if this file type is a symbolic link that is also a directory.

## `is_symlink_file`

```rust
fn is_symlink_file(&self) -> bool
```

Required. Stable since 1.64.0.

Returns `true` if this file type is a symbolic link that is also a file.

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/fs.rs#L785).
