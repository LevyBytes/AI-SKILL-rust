# `std::os::unix::fs::MetadataExt`: `mtime` and `mtime_nsec`

## `mtime`

```rust
fn mtime(&self) -> i64
```

Required. Stable since 1.1.0.

Returns the last modification time of the file, in seconds since Unix Epoch.

### Examples

```rust,ignore
use std::fs;
use std::os::unix::fs::MetadataExt;
use std::io;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    let last_modification_time = meta.mtime();
    Ok(())
}
```

## `mtime_nsec`

```rust
fn mtime_nsec(&self) -> i64
```

Required. Stable since 1.1.0.

Returns the last modification time of the file, in nanoseconds since [`mtime`](#mtime).

### Examples

```rust,ignore
use std::fs;
use std::os::unix::fs::MetadataExt;
use std::io;

fn main() -> io::Result<()> {
    let meta = fs::metadata("some_file")?;
    let nano_last_modification_time = meta.mtime_nsec();
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/fs.rs#L758).
