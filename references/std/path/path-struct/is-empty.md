# `Path`: `is_empty`

```rust
pub fn is_empty(&self) -> bool
```

`impl Path`. Stable since 1.98.0.

Checks whether the `Path` is empty.

Passing an empty path to most OS filesystem APIs will always result in an error.

[Pushing](../path-buf-struct/push.md) an empty path to an existing path will append a directory separator unless it already ends with a separator or the existing path is itself empty.

## Examples

```rust
use std::path::Path;

let path = Path::new("");
assert!(path.is_empty());

let path = Path::new("foo");
assert!(!path.is_empty());

let path = Path::new(".");
assert!(!path.is_empty());
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L2868).
