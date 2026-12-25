# `Path`: `read_dir`

```rust
pub fn read_dir(&self) -> Result<ReadDir>
```

`impl Path`. Stable since 1.5.0.

Returns an iterator over the entries within a directory.

The iterator will yield instances of [`io::Result<fs::DirEntry>`](../../../../core/io/result-alias.md). New
errors may be encountered after an iterator is initially constructed.

This is an alias to [`fs::read_dir`](../../../fs/read-dir-function.md).

## Examples

```rust,no_run
use std::path::Path;

let path = Path::new("/laputa");
for entry in path.read_dir().expect("the path should point to an existing directory") {
    if let Ok(entry) = entry {
        println!("{:?}", entry.path());
    }
}
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L3519).
