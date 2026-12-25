# `std::fs::DirBuilder`: `new`, `recursive` and `create`

```rust
pub struct DirBuilder { /* private fields */ }
```

`std::fs::DirBuilder`. Stable since 1.6.0.

A builder used to create directories in various manners.

This builder also supports platform-specific options.

## `new`

```rust
#[must_use]
pub fn new() -> DirBuilder
```

`impl DirBuilder`. Stable since 1.6.0.

Creates a new set of options with default mode/security settings for all
platforms and also non-recursive.

### Examples

```rust
use std::fs::DirBuilder;

let builder = DirBuilder::new();
```

## `recursive`

```rust
pub fn recursive(&mut self, recursive: bool) -> &mut Self
```

`impl DirBuilder`. Stable since 1.6.0.

Indicates that directories should be created recursively, creating all
parent directories. Parents that do not exist are created with the same
security and permissions settings.

This option defaults to `false`.

### Examples

```rust
use std::fs::DirBuilder;

let mut builder = DirBuilder::new();
builder.recursive(true);
```

## `create`

```rust
pub fn create<P: AsRef<Path>>(&self, path: P) -> Result<()>
```

`impl DirBuilder`. Stable since 1.6.0.

Creates the specified directory with the options configured in this
builder.

It is considered an error if the directory already exists unless
recursive mode is enabled.

### Examples

```rust,no_run
use std::fs::{self, DirBuilder};

let path = "/tmp/foo/bar/baz";
DirBuilder::new()
    .recursive(true)
    .create(path).unwrap();

assert!(fs::metadata(path).unwrap().is_dir());
```

## Trait implementations

```rust
impl Debug for DirBuilder
impl DirBuilderExt for DirBuilder
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L313).
