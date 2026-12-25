# `Path`: `metadata` and `symlink_metadata`

## `metadata`

```rust
pub fn metadata(&self) -> Result<Metadata>
```

`impl Path`. Stable since 1.5.0.

Queries the file system to get information about a file, directory, etc.

This function will traverse symbolic links to query information about the
destination file.

This is an alias to [`fs::metadata`](../../../fs/metadata-and-symlink-metadata.md#metadata).

### Examples

```rust,no_run
use std::path::Path;

let path = Path::new("/Minas/tirith");
let metadata = path.metadata().expect("the path should point to an existing file or directory");
println!("{:?}", metadata.file_type());
```

## `symlink_metadata`

```rust
pub fn symlink_metadata(&self) -> Result<Metadata>
```

`impl Path`. Stable since 1.5.0.

Queries the metadata about a file without following symlinks.

This is an alias to [`fs::symlink_metadata`](../../../fs/metadata-and-symlink-metadata.md#symlink_metadata).

### Examples

```rust,no_run
use std::path::Path;

let path = Path::new("/Minas/tirith");
let metadata = path.symlink_metadata().expect("the path should exist");
println!("{:?}", metadata.file_type());
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L3339).
