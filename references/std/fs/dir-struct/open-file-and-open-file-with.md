# `std::fs::Dir`: `open_file` and `open_file_with`

## `open_file`

```rust
pub fn open_file<P: AsRef<Path>>(&self, path: P) -> Result<File>
```

`impl Dir`. Nightly-only: `dirfd`.

Attempts to open a file in read-only mode relative to this directory.

This function interprets `path` relative to the directory provided by `self`. To open a file
relative to the current working directory, or at an absolute path, see [`File::open`](../file-struct/open-and-open-buffered.md#open).

### Errors

This function will return an error if `path` does not point to an existing file.
Other errors may also be returned according to [`OpenOptions::open`](../open-options-struct/open.md).

### Examples

```rust,no_run
#![feature(dirfd)]
use std::{fs::Dir, io};

fn main() -> std::io::Result<()> {
    let dir = Dir::open("foo")?;
    let mut f = dir.open_file("bar.txt")?;
    let contents = io::read_to_string(f)?;
    assert_eq!(contents, "Hello, world!");
    Ok(())
}
```

## `open_file_with`

```rust
pub fn open_file_with<P: AsRef<Path>>(&self, path: P, opts: &OpenOptions) -> Result<File>
```

`impl Dir`. Nightly-only: `dirfd`.

Attempts to open a file according to `opts` relative to this directory.

This function interprets `path` relative to the directory provided by `self`. To open a file
relative to the current working directory, or at an absolute path, see [`File::open`](../file-struct/open-and-open-buffered.md#open).

### Errors

This function will return an error if `path` does not point to an existing file.
Other errors may also be returned according to [`OpenOptions::open`](../open-options-struct/open.md).

### Examples

```rust,no_run
#![feature(dirfd)]
use std::{fs::{Dir, OpenOptions}, io::{self, Write}};

fn main() -> io::Result<()> {
    let dir = Dir::open("foo")?;
    let mut opts = OpenOptions::new();
    opts.read(true).write(true);
    let mut f = dir.open_file_with("bar.txt", &opts)?;
    f.write_all(b"Hello, world!")?;
    let contents = io::read_to_string(f)?;
    assert_eq!(contents, "Hello, world!");
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L1682).
