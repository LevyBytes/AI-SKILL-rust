# `File`: `open` and `open_buffered`

## `open`

```rust
pub fn open<P: AsRef<Path>>(path: P) -> Result<File>
```

`impl File`. Stable since 1.0.0.

Attempts to open a file in read-only mode.

See the [`OpenOptions::open`](../open-options-struct/open.md) method for more details.

If you only need to read the entire file contents,
consider [`std::fs::read()`](../read-and-read-to-string.md#read) or
[`std::fs::read_to_string()`](../read-and-read-to-string.md#read_to_string) instead.

### Errors

This function will return an error if `path` does not already exist.
Other errors may also be returned according to [`OpenOptions::open`](../open-options-struct/open.md).

### Examples

```rust,no_run
use std::fs::File;
use std::io::Read;

fn main() -> std::io::Result<()> {
    let mut f = File::open("foo.txt")?;
    let mut data = vec![];
    f.read_to_end(&mut data)?;
    Ok(())
}
```

## `open_buffered`

```rust
pub fn open_buffered<P: AsRef<Path>>(path: P) -> Result<BufReader<File>>
```

`impl File`. Nightly-only: `file_buffered`.

Attempts to open a file in read-only mode with buffering.

See the [`OpenOptions::open`](../open-options-struct/open.md) method, the [`BufReader`](../../../alloc/io/buf-reader-struct/buf-reader-struct.md) type,
and the [`BufRead`](../../../alloc/io/buf-read-trait/buf-read-trait.md) trait for more details.

If you only need to read the entire file contents,
consider [`std::fs::read()`](../read-and-read-to-string.md#read) or
[`std::fs::read_to_string()`](../read-and-read-to-string.md#read_to_string) instead.

### Errors

This function will return an error if `path` does not already exist,
or if memory allocation fails for the new buffer.
Other errors may also be returned according to [`OpenOptions::open`](../open-options-struct/open.md).

### Examples

```rust,no_run
#![feature(file_buffered)]
use std::fs::File;
use std::io::BufRead;

fn main() -> std::io::Result<()> {
    let mut f = File::open_buffered("foo.txt")?;
    assert!(f.capacity() > 0);
    for (line, i) in f.lines().zip(1..) {
        println!("{i:6}: {}", line?);
    }
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L577).
