# `std::os::wasi::fs`: `MetadataExt` and `FileTypeExt`

## `MetadataExt` trait

```rust
pub trait MetadataExt
```

`std::os::wasi::fs::MetadataExt`. Nightly-only: `wasi_ext`.

WASI-specific extensions to [`fs::Metadata`](../../../fs/metadata-struct/metadata-struct.md).

### `dev`

```rust
fn dev(&self) -> u64
```

Required. Nightly-only: `wasi_ext`.

Returns the `st_dev` field of the internal `filestat_t`

### `ino`

```rust
fn ino(&self) -> u64
```

Required. Nightly-only: `wasi_ext`.

Returns the `st_ino` field of the internal `filestat_t`

### `nlink`

```rust
fn nlink(&self) -> u64
```

Required. Nightly-only: `wasi_ext`.

Returns the `st_nlink` field of the internal `filestat_t`

## `FileTypeExt` trait

```rust
pub trait FileTypeExt
```

`std::os::wasi::fs::FileTypeExt`. Nightly-only: `wasi_ext`.

WASI-specific extensions for [`fs::FileType`](../../../fs/file-type-struct/file-type-struct.md).

Adds support for special WASI file types such as block/character devices,
pipes, and sockets.

### `is_block_device`

```rust
fn is_block_device(&self) -> bool
```

Required. Nightly-only: `wasi_ext`.

Returns `true` if this file type is a block device.

### `is_char_device`

```rust
fn is_char_device(&self) -> bool
```

Required. Nightly-only: `wasi_ext`.

Returns `true` if this file type is a character device.

### `is_socket`

```rust
fn is_socket(&self) -> bool
```

Required. Nightly-only: `wasi_ext`.

Returns `true` if this file type is any type of socket.

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/wasi/fs.rs#L326).
