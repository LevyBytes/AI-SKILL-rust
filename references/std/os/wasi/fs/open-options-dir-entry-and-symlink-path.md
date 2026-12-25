# `std::os::wasi::fs`: `OpenOptionsExt::custom_flags`, `DirEntryExt::ino` and `symlink_path`

## `std::os::wasi::fs` module

Module `std::os::wasi::fs`. Nightly-only: `wasi_ext`.

WASIp1-specific extensions to primitives in the [`std::fs`](../../../fs/fs-module.md) module.

## `OpenOptionsExt` trait

```rust
pub trait OpenOptionsExt
```

`std::os::wasi::fs::OpenOptionsExt`. Nightly-only: `wasi_ext`.

WASI-specific extensions to [`OpenOptions`](../../../fs/open-options-struct/open-options-struct.md).

### `custom_flags`

```rust
fn custom_flags(&mut self, flags: i32) -> &mut Self
```

Required. Nightly-only: `wasi_ext`.

Pass custom flags to the `flags` argument of `open`.

## `DirEntryExt` trait

```rust
pub trait DirEntryExt
```

`std::os::wasi::fs::DirEntryExt`. Nightly-only: `wasi_ext`.

WASI-specific extension methods for [`fs::DirEntry`](../../../fs/dir-entry-struct/dir-entry-struct.md).

### `ino`

```rust
fn ino(&self) -> u64
```

Required. Nightly-only: `wasi_ext`.

Returns the underlying `d_ino` field of the `dirent_t`

## `symlink_path`

```rust
pub fn symlink_path<P: AsRef<Path>, U: AsRef<Path>>(
    old_path: P,
    new_path: U,
) -> Result<()>
```

`std::os::wasi::fs::symlink_path`. Nightly-only: `wasi_ext`.

Creates a symbolic link.

This is a convenience API similar to `std::os::unix::fs::symlink` and
`std::os::windows::fs::symlink_file` and `std::os::windows::fs::symlink_dir`.

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/wasi/fs.rs).
