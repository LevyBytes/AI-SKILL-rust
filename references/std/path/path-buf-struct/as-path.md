# `PathBuf`: `as_path`

```rust
#[must_use]
pub fn as_path(&self) -> &Path
```

`impl PathBuf`. Stable since 1.0.0.

Coerces to a [`Path`](../path-struct/path-struct.md) slice.

## Examples

```rust
use std::path::{Path, PathBuf};

let p = PathBuf::from("/test");
assert_eq!(Path::new("/test"), p.as_path());
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L1276).
