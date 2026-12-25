# `OpenOptions`: `truncate`

```rust
pub fn truncate(&mut self, truncate: bool) -> &mut Self
```

`impl OpenOptions`. Stable since 1.0.0.

Sets the option for truncating a previous file.

If a file is successfully opened with this option set to true, it will truncate
the file to 0 length if it already exists.

The file must be opened with write access for truncate to work.

## Examples

```rust,no_run
use std::fs::OpenOptions;

let file = OpenOptions::new().write(true).truncate(true).open("foo.txt");
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L2047).
