# `Seek`: moving with `seek`, `seek_relative` and `rewind`

## `seek`

```rust
fn seek(&mut self, pos: SeekFrom) -> Result<u64>
```

Required. Stable since 1.0.0.

Seek to an offset, in bytes, in a stream.

A seek beyond the end of a stream is allowed, but behavior is defined
by the implementation.

If the seek operation completed successfully,
this method returns the new position from the start of the stream.
That position can be used later with [`SeekFrom::Start`](../seek-from-enum.md).

### Errors

Seeking can fail, for example because it might involve flushing a buffer.

Seeking to a negative offset is considered an error.

## `rewind`

```rust
fn rewind(&mut self) -> Result<()>
```

Provided. Stable since 1.55.0.

Rewind to the beginning of a stream.

This is a convenience method, equivalent to `seek(SeekFrom::Start(0))`.

### Errors

Rewinding can fail, for example because it might involve flushing a buffer.

### Example

```rust,no_run
use std::io::{Read, Seek, Write};
use std::fs::OpenOptions;

let mut f = OpenOptions::new()
    .write(true)
    .read(true)
    .create(true)
    .open("foo.txt")?;

let hello = "Hello!\n";
write!(f, "{hello}")?;
f.rewind()?;

let mut buf = String::new();
f.read_to_string(&mut buf)?;
assert_eq!(&buf, hello);
# std::io::Result::Ok(())
```

## `seek_relative`

```rust
fn seek_relative(&mut self, offset: i64) -> Result<()>
```

Provided. Stable since 1.80.0.

Seeks relative to the current position.

This is equivalent to `self.seek(SeekFrom::Current(offset))` but
doesn't return the new position which can allow some implementations
such as `BufReader` to perform more efficient seeks.

### Example

```rust,no_run
use std::{
    io::{self, Seek},
    fs::File,
};

fn main() -> io::Result<()> {
    let mut f = File::open("foo.txt")?;
    f.seek_relative(10)?;
    assert_eq!(f.stream_position()?, 10);
    Ok(())
}
```

Source: [`seek.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/seek.rs#L45).
