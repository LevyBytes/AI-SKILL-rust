# `std::os::unix::fs::MetadataExt`: `mode`, `uid` and `gid`

## `mode`

```rust
fn mode(&self) -> u32
```

Required. Stable since 1.1.0.

Returns the rights applied to this file.

### Examples

```rust,ignore
use std::fs;
use std::os::unix::fs::MetadataExt;
use std::io;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    let mode = meta.mode();
    let user_has_write_access      = mode & 0o200;
    let user_has_read_write_access = mode & 0o600;
    let group_has_read_access      = mode & 0o040;
    let others_have_exec_access    = mode & 0o001;
    Ok(())
}
```

## `uid`

```rust
fn uid(&self) -> u32
```

Required. Stable since 1.1.0.

Returns the user ID of the owner of this file.

### Examples

```rust,ignore
use std::fs;
use std::os::unix::fs::MetadataExt;
use std::io;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    let user_id = meta.uid();
    Ok(())
}
```

## `gid`

```rust
fn gid(&self) -> u32
```

Required. Stable since 1.1.0.

Returns the group ID of the owner of this file.

### Examples

```rust,ignore
use std::fs;
use std::os::unix::fs::MetadataExt;
use std::io;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    let group_id = meta.gid();
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/fs.rs#L612).
