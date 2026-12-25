# `std::fs::Dir`: `open_dir` and `open_dir_with`

## `open_dir`

```rust
pub fn open_dir<P: AsRef<Path>>(&self, path: P) -> Result<Self>
```

`impl Dir`. Nightly-only: `dirfd`.

Attempts to open a directory in read-only mode relative to this directory.

This function interprets `path` relative to the directory provided by `self`. To open a directory
relative to the current working directory, or at an absolute path, see [`Dir::open`](open-and-open-with.md#open).

### Errors

[Error when `path` is no existing directory](remove-dir.md#errors).

### Examples

```rust,no_run
#![feature(dirfd)]
use std::{fs::Dir};

fn main() -> std::io::Result<()> {
    let dir = Dir::open("foo")?;
    let foobar = dir.open_dir("bar")?;
    Ok(())
}
```

## `open_dir_with`

```rust
pub fn open_dir_with<P: AsRef<Path>>(&self, path: P, opts: &OpenOptions) -> Result<Self>
```

`impl Dir`. Nightly-only: `dirfd`.

Attempts to open a directory relative to this directory according to `opts`.

This function interprets `path` relative to the directory provided by `self`. To open a directory
relative to the current working directory, or at an absolute path, see [`Dir::open`](open-and-open-with.md#open).

### Errors

This function will return errors according to [`OpenOptions::open`](../open-options-struct/open.md).

### Examples

```rust,no_run
#![feature(dirfd)]
use std::fs::{Dir, OpenOptions};

fn main() -> std::io::Result<()> {
    let dir = Dir::open("foo")?;
    let foobar_w = dir.open_dir_with("bar", &OpenOptions::new().write(true))?;
    Ok(())
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L1813).
