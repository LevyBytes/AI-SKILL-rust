# `std::fs::Dir`: `open` and `open_with`

## `open`

```rust
pub fn open<P: AsRef<Path>>(path: P) -> Result<Self>
```

`impl Dir`. Nightly-only: `dirfd`.

Attempts to open a directory at `path` in read-only mode.

This function opens a directory. To open a file instead, see [`File::open`](../file-struct/open-and-open-buffered.md#open).

### Errors

[Error when `path` is no existing directory](remove-dir.md#errors).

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

## `open_with`

```rust
pub fn open_with<P: AsRef<Path>>(path: P, opts: &OpenOptions) -> Result<Self>
```

`impl Dir`. Nightly-only: `dirfd`.

Attempts to open a directory at `path` according to `opts`.

This function opens a directory. To open a file instead, see [`File::open`](../file-struct/open-and-open-buffered.md#open).

### Errors

[Error when `path` is no existing directory](remove-dir.md#errors).

### Examples

```rust,no_run
#![feature(dirfd)]
use std::{fs::{Dir, OpenOptions}, io};

fn main() -> std::io::Result<()> {
    let dir = Dir::open_with("foo", &OpenOptions::new().read(true))?;
    let mut f = dir.open_file("bar.txt")?;
    let contents = io::read_to_string(f)?;
    assert_eq!(contents, "Hello, world!");
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L1576).
