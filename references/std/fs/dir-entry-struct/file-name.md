# `DirEntry`: `file_name`

```rust
#[must_use]
pub fn file_name(&self) -> OsString
```

`impl DirEntry`. Stable since 1.1.0.

Returns the file name of this directory entry without any
leading path component(s).

As an example,
the output of the function will result in "foo" for all the following paths:

- "./foo"
- "/the/foo"
- "../../foo"

## Examples

```rust
use std::fs;

if let Ok(entries) = fs::read_dir(".") {
    for entry in entries {
        if let Ok(entry) = entry {
            // Here, `entry` is a `DirEntry`.
            println!("{:?}", entry.file_name());
        }
    }
}
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L2885).
