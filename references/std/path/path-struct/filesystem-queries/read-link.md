# `Path`: `read_link`

```rust
pub fn read_link(&self) -> Result<PathBuf>
```

`impl Path`. Stable since 1.5.0.

Reads a symbolic link, returning the file that the link points to.

This is an alias to [`fs::read_link`](../../../fs/read-link-function.md).

## Examples

```rust,no_run
use std::path::Path;

let path = Path::new("/laputa/sky_castle.rs");
let path_link = path.read_link().expect("the path should be an existing symbolic link");
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L3494).
