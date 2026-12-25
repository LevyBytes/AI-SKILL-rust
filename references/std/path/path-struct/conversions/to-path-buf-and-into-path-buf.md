# `Path`: `to_path_buf` and `into_path_buf`

## `to_path_buf`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub fn to_path_buf(&self) -> PathBuf
```

`impl Path`. Stable since 1.0.0.

Converts a `Path` to an owned [`PathBuf`](../../path-buf-struct/path-buf-struct.md).

### Examples

```rust
use std::path::{Path, PathBuf};

let path_buf = Path::new("foo.txt").to_path_buf();
assert_eq!(path_buf, PathBuf::from("foo.txt"));
```

## `into_path_buf`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub fn into_path_buf(self: Box<Self>) -> PathBuf
```

`impl Path`. Stable since 1.20.0.

Converts a [`Box<Path>`](../../../../alloc/boxed/box-struct/box-struct.md) into a [`PathBuf`](../../path-buf-struct/path-buf-struct.md) without copying or
allocating.

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L2529).
