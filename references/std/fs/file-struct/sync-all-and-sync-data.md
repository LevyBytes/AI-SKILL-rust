# `File`: `sync_all` and `sync_data`

## `sync_all`

```rust
pub fn sync_all(&self) -> Result<()>
```

`impl File`. Stable since 1.0.0.

Attempts to sync all OS-internal file content and metadata to disk.

This function will attempt to ensure that all in-memory data reaches the
filesystem before returning.

This can be used to handle errors that would otherwise only be caught
when the `File` is closed, as dropping a `File` will ignore all errors.
Note, however, that `sync_all` is generally more expensive than closing
a file by dropping it, because the latter is not required to block until
the data has been written to the filesystem.

If synchronizing the metadata is not required, use [`sync_data`](#sync_data) instead.

### Examples

```rust,no_run
use std::fs::File;
use std::io::prelude::*;

fn main() -> std::io::Result<()> {
    let mut f = File::create("foo.txt")?;
    f.write_all(b"Hello, world!")?;

    f.sync_all()?;
    Ok(())
}
```

## `sync_data`

```rust
pub fn sync_data(&self) -> Result<()>
```

`impl File`. Stable since 1.0.0.

This function is similar to [`sync_all`](#sync_all), except that it might not
synchronize file metadata to the filesystem.

This is intended for use cases that must synchronize content, but don't
need the metadata on disk. The goal of this method is to reduce disk
operations.

Note that some platforms may simply implement this in terms of
[`sync_all`](#sync_all).

### Examples

```rust,no_run
use std::fs::File;
use std::io::prelude::*;

fn main() -> std::io::Result<()> {
    let mut f = File::create("foo.txt")?;
    f.write_all(b"Hello, world!")?;

    f.sync_data()?;
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L783).
